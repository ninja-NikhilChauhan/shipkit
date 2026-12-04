"""Fees and the delivery timeline. Every amount is in paise."""

DELIVERY_FEE = 3_000                   # ₹30 on orders with items below FREE_DELIVERY_FROM
FREE_DELIVERY_FROM = 19_900            # ₹199 of items or more: delivery is free
HANDLING_FEE = 500                     # ₹5 on every order
DELIVERY_MINUTES = 10                  # groceries in 10 minutes
STAGES = [                             # minutes after the order, and the order's status from then on
    (0, "Order placed"),
    (1, "Packed"),
    (3, "Out for delivery"),
    (DELIVERY_MINUTES, "Delivered"),
]
