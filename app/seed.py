"""Sample data: five categories and thirty products, some running low and some out of stock.
The app loads it into an empty database on its first request (on Vercel, every new copy of the app starts this
way), the tests use it, and `python -m app.seed` resets shipkit.db for a demo."""
import os

from app.db import connect, db_path, init_db

CATEGORIES = [
    ("fruits-vegetables", "Fruits & Vegetables"),
    ("dairy-bread-eggs", "Dairy, Bread & Eggs"),
    ("snacks", "Snacks"),
    ("drinks", "Drinks"),
    ("household", "Household"),
]
PRODUCTS = [   # category, name, unit, emoji, price in paise, stock
    ("fruits-vegetables", "Bananas", "6 pcs", "🍌", 4_800, 40),
    ("fruits-vegetables", "Alphonso Mangoes", "2 pcs", "🥭", 19_900, 3),
    ("fruits-vegetables", "Tomatoes", "500 g", "🍅", 3_200, 25),
    ("fruits-vegetables", "Onions", "1 kg", "🧅", 4_500, 50),
    ("fruits-vegetables", "Potatoes", "1 kg", "🥔", 3_800, 30),
    ("fruits-vegetables", "Coriander", "100 g", "🌿", 1_200, 0),
    ("fruits-vegetables", "Shimla Apples", "4 pcs", "🍎", 12_000, 12),
    ("dairy-bread-eggs", "Toned Milk", "500 ml", "🥛", 2_800, 60),
    ("dairy-bread-eggs", "Paneer", "200 g", "🧀", 9_000, 2),
    ("dairy-bread-eggs", "Curd", "400 g", "🥣", 4_500, 18),
    ("dairy-bread-eggs", "Brown Bread", "400 g", "🍞", 5_000, 10),
    ("dairy-bread-eggs", "Eggs", "6 pcs", "🥚", 4_800, 0),
    ("dairy-bread-eggs", "Butter", "100 g", "🧈", 5_800, 22),
    ("snacks", "Masala Chips", "52 g", "🍟", 2_000, 80),
    ("snacks", "Aloo Bhujia", "200 g", "🥨", 5_500, 15),
    ("snacks", "Dark Chocolate", "80 g", "🍫", 9_900, 4),
    ("snacks", "Peanut Chikki", "100 g", "🥜", 3_000, 9),
    ("snacks", "Popcorn", "60 g", "🍿", 3_500, 0),
    ("drinks", "Cold Coffee", "200 ml", "🧋", 4_000, 20),
    ("drinks", "Coconut Water", "200 ml", "🥥", 4_500, 7),
    ("drinks", "Mango Lassi", "180 ml", "🥤", 3_000, 1),
    ("drinks", "Masala Chai Mix", "250 g", "🍵", 15_000, 14),
    ("drinks", "Sparkling Water", "300 ml", "💧", 2_500, 30),
    ("household", "Dishwash Liquid", "500 ml", "🧴", 9_900, 11),
    ("household", "Detergent", "1 kg", "🧺", 12_900, 8),
    ("household", "Tissue Rolls", "4 rolls", "🧻", 11_000, 0),
    ("household", "Garbage Bags", "30 pcs", "🗑️", 8_900, 16),
    ("household", "Matchboxes", "10 pcs", "🔥", 2_000, 3),
    ("household", "Steel Scrubber", "3 pcs", "🧽", 4_000, 25),
    ("household", "Floor Cleaner", "1 l", "🫧", 18_900, 6),
]


def seed():
    """Load the sample data into the database if it has no products yet. Returns the product ids by name."""
    init_db()
    with connect() as conn:
        if not conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]:
            category_ids = {slug: conn.execute("INSERT INTO categories (slug, name) VALUES (?, ?)", (slug, name)).lastrowid
                            for slug, name in CATEGORIES}
            for category, name, unit, emoji, price, stock in PRODUCTS:
                conn.execute("INSERT INTO products (category_id, name, unit, emoji, price_paise, stock) "
                             "VALUES (?, ?, ?, ?, ?, ?)", (category_ids[category], name, unit, emoji, price, stock))
        return {row["name"]: row["id"] for row in conn.execute("SELECT id, name FROM products")}


_ready = set()


def ensure_seeded():
    """Seed the database once per process and file, the first time a request needs it."""
    if db_path() not in _ready:
        seed()
        _ready.add(db_path())


if __name__ == "__main__":
    if os.path.exists(db_path()):
        os.remove(db_path())
    seed()
    print(f"Loaded the sample groceries into {db_path()}")
