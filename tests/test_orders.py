from app.orders.status import status_at
from conftest import NOW, add

DETAILS = {"name": "Riya", "phone": "9876543210", "address": "Flat 4B, Lake View, Indiranagar"}


def test_status_over_ten_minutes():
    placed = "2026-12-05 19:30:00"
    assert status_at(placed, "2026-12-05 19:30:20") == {"stage": "Order placed", "minutes_left": 10}
    assert status_at(placed, "2026-12-05 19:32:00")["stage"] == "Packed"
    assert status_at(placed, "2026-12-05 19:36:30") == {"stage": "Out for delivery", "minutes_left": 4}
    assert status_at(placed, "2026-12-05 19:41:00") == {"stage": "Delivered", "minutes_left": 0}


def place(client, products):
    add(client, products["Bananas"], times=5)
    return client.post("/checkout", data=DETAILS, follow_redirects=False).headers["location"]


def test_order_page(client, products):
    page = client.get(place(client, products)).text
    assert "Order placed · arriving in 10 min" in page and "Bananas × 5" in page
    assert "Free" in page and "Paid" in page and "₹245" in page and "7:30 pm" in page


def test_order_status_api(client, products, monkeypatch):
    order_id = place(client, products).rsplit("/", 1)[1]
    monkeypatch.setenv("SHIPKIT_NOW", "2026-12-05 19:35:00")
    assert client.get(f"/api/orders/{order_id}").json() == {
        "id": int(order_id), "total_paise": 24_500, "stage": "Out for delivery", "minutes_left": 5}


def test_my_orders_and_nobody_elses(client, other_client, products):
    location = place(client, products)
    assert "Order #" in client.get("/orders").text
    assert other_client.get(location).status_code == 404
    assert "No orders yet." in other_client.get("/orders").text
