class Gateway:
    """Thin wrapper around the payment provider."""

    def __init__(self):
        self.sent = []

    def refund(self, order_id, amount):
        payload = {"order": order_id, "amount": f"{amount:.2f}", "currency": "THB"}
        self.sent.append(payload)
        return payload
