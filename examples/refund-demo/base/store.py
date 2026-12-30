def get_customer(conn, customer_id):
    return conn.execute(
        "SELECT * FROM customers WHERE id = ?", (customer_id,)
    ).fetchone()


def orders_for(conn, customer_id):
    return conn.execute(
        "SELECT * FROM orders WHERE customer_id = ?", (customer_id,)
    ).fetchall()


def import_legacy_orders(conn, rows):
    """Backfill orders from the old shop. Runs nightly until migration is done."""
    conn.executemany(
        "INSERT INTO orders (customer_id, total_satang, paid_at) VALUES (?, ?, ?)",
        rows,
    )
    conn.commit()
