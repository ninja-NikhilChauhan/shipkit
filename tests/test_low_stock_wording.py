from conftest import add

def test_low_stock_shows_correct_text_home(client, products):
    # Paneer has stock 2 in seed data
    page = client.get("/").text
    assert "Only 2 left in stock" in page

def test_no_low_stock_label_for_high_stock_home(client, products):
    # Bananas have stock >=5, should not show low-stock line
    page = client.get("/").text
    # Ensure no "Only N left in stock" for Bananas specifically
    assert "Only" not in page or "Only 5 left in stock" not in page

def test_out_of_stock_shows_out_of_stock_not_low_stock(client, products):
    # Eggs are out of stock
    page = client.get("/c/dairy-bread-eggs").text
    assert "Out of stock" in page
    assert "Only 0 left" not in page
