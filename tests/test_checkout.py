from app.checkout.pricing import summary
from conftest import add

DETAILS = {"name": "Riya", "phone": "9876543210", "address": "Flat 4B, Lake View, Indiranagar"}


def lines(*items):
    return [{"line_paise": paise} for paise in items]


def test_small_order_pays_delivery():
    assert summary(lines(4_800, 3_200)) == {"items": 8_000, "delivery_fee": 3_000, "handling_fee": 500, "total": 11_500}


def test_delivery_is_free_from_199():
    assert summary(lines(19_900))["delivery_fee"] == 0
    assert summary(lines(19_899))["delivery_fee"] == 3_000


def test_empty_cart_owes_nothing():
    assert summary([])["total"] == 0


def test_checkout_page_shows_the_bill(client, products):
    add(client, products["Bananas"])
    page = client.get("/checkout").text
    assert "Delivery fee" in page and "₹30" in page and "Place order · ₹83" in page


def test_empty_cart_goes_back_to_the_cart(client):
    response = client.get("/checkout", follow_redirects=False)
    assert response.status_code == 303 and response.headers["location"] == "/cart"


def test_bad_phone_is_refused(client, products):
    add(client, products["Bananas"])
    response = client.post("/checkout", data={**DETAILS, "phone": "12345"})
    assert response.status_code == 400 and "Please enter a 10-digit mobile number." in response.text


def test_placing_an_order_takes_stock_and_empties_the_cart(client, products):
    add(client, products["Alphonso Mangoes"], times=2)
    response = client.post("/checkout", data=DETAILS, follow_redirects=False)
    assert response.status_code == 303 and response.headers["location"].startswith("/orders/")
    assert client.get("/api/cart").json()["lines"] == []
    mangoes = [p for p in client.get("/api/products").json() if p["name"] == "Alphonso Mangoes"][0]
    assert mangoes["stock"] == 1


def test_last_item_bought_by_someone_else(client, other_client, products):
    add(client, products["Mango Lassi"])
    add(other_client, products["Mango Lassi"])
    client.post("/checkout", data=DETAILS)
    response = other_client.post("/checkout", data=DETAILS)
    assert response.status_code == 400 and "Mango Lassi sold out while you were checking out" in response.text
