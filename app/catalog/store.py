"""The catalogue: categories and products, read from the database."""
from app.db import connect


def list_categories():
    with connect() as conn:
        return [dict(row) for row in conn.execute("SELECT id, slug, name FROM categories ORDER BY id")]


def get_category(slug):
    with connect() as conn:
        row = conn.execute("SELECT id, slug, name FROM categories WHERE slug = ?", (slug,)).fetchone()
    return dict(row) if row else None


def list_products(category_id=None):
    """Every product, or one category's, in catalogue order."""
    query = "SELECT * FROM products" + (" WHERE category_id = ?" if category_id else "") + " ORDER BY id"
    with connect() as conn:
        return [dict(row) for row in conn.execute(query, (category_id,) if category_id else ())]


def get_product(product_id):
    with connect() as conn:
        row = conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    return dict(row) if row else None
