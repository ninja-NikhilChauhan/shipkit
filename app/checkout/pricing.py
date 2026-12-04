"""The bill: the items, the delivery fee (free from ₹199 of items), the handling fee and the total."""
from app.settings import DELIVERY_FEE, FREE_DELIVERY_FROM, HANDLING_FEE


def summary(lines):
    items = sum(line["line_paise"] for line in lines)
    if not lines:
        return {"items": 0, "delivery_fee": 0, "handling_fee": 0, "total": 0}
    delivery = 0 if items >= FREE_DELIVERY_FROM else DELIVERY_FEE
    return {"items": items, "delivery_fee": delivery, "handling_fee": HANDLING_FEE,
            "total": items + delivery + HANDLING_FEE}
