from conftest import add


def test_add_to_cart(client, products):
    response = add(client, products["Bananas"])
    assert response.status_code == 303
    page = client.get("/cart").text
    assert "Bananas (6 pcs)" in page and "Cart (1)" in page


def test_adding_again_adds_one_more(client, products):
    add(client, products["Bananas"], times=2)
    lines = client.get("/api/cart").json()["lines"]
    assert [(line["name"], line["quantity"], line["line_paise"]) for line in lines] == [("Bananas", 2, 9_600)]


def test_out_of_stock_is_refused(client, products):
    response = add(client, products["Eggs"])
    assert response.status_code == 400 and "Sorry, Eggs is out of stock." in response.text


def test_never_more_than_the_stock(client, products):
    add(client, products["Paneer"], times=2)
    response = add(client, products["Paneer"])
    assert response.status_code == 400 and "Sorry, we have only 2 of Paneer." in response.text
    assert client.get("/api/cart").json()["lines"][0]["quantity"] == 2


def test_change_quantity_and_remove(client, products):
    add(client, products["Onions"])
    client.post("/cart/update", data={"product_id": products["Onions"], "quantity": 3})
    assert client.get("/api/cart").json()["lines"][0]["quantity"] == 3
    client.post("/cart/update", data={"product_id": products["Onions"], "quantity": 0})
    assert client.get("/api/cart").json()["lines"] == []


def test_two_shoppers_have_their_own_carts(client, other_client, products):
    add(client, products["Bananas"])
    assert other_client.get("/api/cart").json()["lines"] == []
