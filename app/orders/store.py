"""Orders: placing one (taking the items out of stock and emptying the cart, all at once), and reading them back."""
from app.cart.store import clear_cart
from app.clock import now
from app.db import connect


class OutOfStock(Exception):
    """Someone else bought the last ones while this shopper was checking out."""


def place_order(shopper, lines, totals, name, phone, address):
    """Save the order and return its id. Everything happens in one transaction: if any item is short, nothing
    changes."""
    with connect() as conn:
        for line in lines:
            taken = conn.execute("UPDATE products SET stock = stock - ? WHERE id = ? AND stock >= ?",
                                 (line["quantity"], line["product_id"], line["quantity"])).rowcount
            if not taken:
                conn.rollback()
                raise OutOfStock(f"Sorry, {line['name']} sold out while you were checking out. Change your cart.")
        order_id = conn.execute(
            "INSERT INTO orders (shopper, name, phone, address, items_paise, delivery_fee_paise, handling_fee_paise, "
            "total_paise, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (shopper, name, phone, address, totals["items"], totals["delivery_fee"], totals["handling_fee"],
             totals["total"], now())).lastrowid
        conn.executemany("INSERT INTO order_items (order_id, product_id, name, price_paise, quantity) VALUES (?, ?, ?, ?, ?)",
                         [(order_id, line["product_id"], line["name"], line["price_paise"], line["quantity"])
                          for line in lines])
        clear_cart(conn, shopper)
    return order_id


def get_order(order_id, shopper):
    """One of this shopper's orders with its items, or None (another shopper's order is not shown)."""
    with connect() as conn:
        order = conn.execute("SELECT * FROM orders WHERE id = ? AND shopper = ?", (order_id, shopper)).fetchone()
        if order is None:
            return None
        items = conn.execute("SELECT * FROM order_items WHERE order_id = ? ORDER BY rowid", (order_id,)).fetchall()
    return {**dict(order), "items": [dict(item) for item in items]}


def list_orders(shopper):
    with connect() as conn:
        return [dict(row) for row in conn.execute("SELECT * FROM orders WHERE shopper = ? ORDER BY id DESC", (shopper,))]
