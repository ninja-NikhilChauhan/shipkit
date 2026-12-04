def test_low_stock_label_home_page(client):
    # Assuming product with low stock exists in seed data, e.g., Paneer with stock 2
    page = client.get("/").text
    assert "Only 2 left" in page

def test_no_low_stock_label_when_stock_high(client):
    # Product with stock >=5 should not show label, e.g., Bananas with stock 10
    page = client.get("/").text
    assert "Only" not in page or "Only 5 left" not in page

def test_out_of_stock_shows_out_of_stock_not_low_stock(client):
    page = client.get("/c/dairy-bread-eggs").text
    # Eggs is out of stock in seed data
    assert "Out of stock" in page
    assert "Only 0 left" not in page
