"""Proves that the planted assumptions really break. Run: python verify.py"""
import pathlib
import sqlite3
import sys

HERE = pathlib.Path(__file__).parent
sys.path[:0] = [str(HERE / "base"), str(HERE / "change")]

import app  # noqa: E402
import refunds  # noqa: E402,F401  (registers the route)
from gateway import Gateway  # noqa: E402
from store import import_legacy_orders  # noqa: E402


def shop(email="A@example.com"):
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.executescript((HERE / "base" / "schema.sql").read_text(encoding="utf-8"))
    conn.execute("INSERT INTO customers VALUES (1, 'Ann', ?)", (email,))
    return conn


def add_order(conn, satang, paid_at):
    conn.execute(
        "INSERT INTO orders (customer_id, total_satang, paid_at) VALUES (1, ?, ?)",
        (satang, paid_at),
    )


def check(label, ok):
    print(("ok    " if ok else "FAIL  ") + label)
    return ok


results = []

conn, gw = shop(), Gateway()
add_order(conn, 50000, "2026-12-01")
app.handle(conn, gw, "refund_latest", 1)
results.append(check(
    "units: a 500.00 THB order is refunded as " + gw.sent[0]["amount"],
    gw.sent[0]["amount"] == "50000.00",
))

conn, gw = shop(), Gateway()
add_order(conn, 50000, "2026-12-01")
import_legacy_orders(conn, [(1, 9900, "2019-01-01")])
out = app.handle(conn, gw, "refund_latest", 1)
results.append(check(
    "order: after a legacy import, the 2019 order is refunded instead of the 2026 one",
    out["refunded"] == 2,
))

conn, gw = shop(email=None), Gateway()
add_order(conn, 50000, "2026-12-01")
try:
    app.handle(conn, gw, "refund_latest", 1)
except AttributeError:
    pass
results.append(check(
    f"chain: customer without email is refunded {len(gw.sent)} times",
    len(gw.sent) == 3,
))

conn, gw = shop(), Gateway()
try:
    app.handle(conn, gw, "refund_latest", 1)
    crashed = False
except IndexError:
    crashed = True
results.append(check("presence: customer with no orders crashes the route", crashed))

sys.exit(0 if all(results) else 1)
