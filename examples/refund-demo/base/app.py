from store import get_customer

ROUTES = {}


def route(name):
    def register(fn):
        ROUTES[name] = fn
        return fn
    return register


def with_retry(fn, attempts=3):
    for attempt in range(attempts):
        try:
            return fn()
        except Exception:
            if attempt == attempts - 1:
                raise


def handle(conn, gateway, name, customer_id):
    if get_customer(conn, customer_id) is None:
        return {"error": "customer not found"}
    return with_retry(lambda: ROUTES[name](conn, gateway, customer_id))
