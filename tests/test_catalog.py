from app.catalog.store import list_categories


def test_five_categories_in_order():
    assert [c["name"] for c in list_categories()] == [
        "Fruits & Vegetables", "Dairy, Bread & Eggs", "Snacks", "Drinks", "Household"]


def test_home_page_shows_every_shelf(client):
    page = client.get("/").text
    assert "Fruits &amp; Vegetables" in page and "Household" in page
    assert "Bananas" in page and "₹48" in page and 'aria-label="Add Bananas"' in page


def test_out_of_stock_cannot_be_added_from_the_page(client):
    page = client.get("/c/dairy-bread-eggs").text
    assert 'aria-label="Eggs: out of stock"' in page and 'aria-label="Add Eggs"' not in page


def test_category_page_shows_only_its_products(client):
    page = client.get("/c/snacks").text
    assert "Masala Chips" in page and "Bananas" not in page


def test_unknown_category(client):
    assert client.get("/c/toys").status_code == 404


def test_products_api(client):
    drinks = client.get("/api/products", params={"category": "drinks"}).json()
    assert [p["name"] for p in drinks][:2] == ["Cold Coffee", "Coconut Water"]
    assert drinks[0]["price_paise"] == 4_000 and drinks[0]["stock"] == 20
    assert len(client.get("/api/products").json()) == 30
