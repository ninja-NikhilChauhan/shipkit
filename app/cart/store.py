"""Each shopper's cart, kept in the database under the shopper's id."""
from app.db import connect


def cart_lines(shopper):
    """The cart as lines: the product's details, the quantity and the line total, in the order they were added."""
    with connect() as conn:
        rows = conn.execute(
            "SELECT p.id AS product_id, p.name, p.unit, p.emoji, p.price_paise, p.stock, c.quantity "
            "FROM cart_items c JOIN products p ON p.id = c.product_id WHERE c.shopper = ? ORDER BY c.rowid",
            (shopper,)).fetchall()
    return [{**dict(row), "line_paise": row["price_paise"] * row["quantity"]} for row in rows]


def quantity_in_cart(shopper, product_id):
    with connect() as conn:
        row = conn.execute("SELECT quantity FROM cart_items WHERE shopper = ? AND product_id = ?",
                           (shopper, product_id)).fetchone()
    return row["quantity"] if row else 0


def set_quantity(shopper, product_id, quantity):
    """Put this many of a product in the cart; 0 takes it out."""
    with connect() as conn:
        if quantity <= 0:
            conn.execute("DELETE FROM cart_items WHERE shopper = ? AND product_id = ?", (shopper, product_id))
        else:
            conn.execute("INSERT INTO cart_items (shopper, product_id, quantity) VALUES (?, ?, ?) "
                         "ON CONFLICT (shopper, product_id) DO UPDATE SET quantity = excluded.quantity",
                         (shopper, product_id, quantity))


def cart_count(shopper):
    """How many items are in the cart, for the menu bar."""
    with connect() as conn:
        return conn.execute("SELECT COALESCE(SUM(quantity), 0) FROM cart_items WHERE shopper = ?",
                            (shopper,)).fetchone()[0]


def clear_cart(conn, shopper):
    conn.execute("DELETE FROM cart_items WHERE shopper = ?", (shopper,))
