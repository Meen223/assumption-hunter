from app import route
from store import get_customer, orders_for


@route("refund_latest")
def refund_latest(conn, gateway, customer_id):
    """Refund the customer's most recent order."""
    latest = orders_for(conn, customer_id)[-1]

    gateway.refund(latest["id"], latest["total_satang"])
    conn.execute("UPDATE orders SET status = 'refunded' WHERE id = ?", (latest["id"],))
    conn.commit()

    customer = get_customer(conn, customer_id)
    return {"refunded": latest["id"], "receipt_to": customer["email"].lower()}
