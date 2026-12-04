"""What may go in a cart: only products in stock, and never more than the stock."""


def quantity_problem(product, quantity):
    """Why this many of the product cannot be in a cart, or None if it can."""
    if product is None:
        return "That product does not exist."
    if product["stock"] == 0:
        return f"Sorry, {product['name']} is out of stock."
    if quantity > product["stock"]:
        return f"Sorry, we have only {product['stock']} of {product['name']}."
    return None
