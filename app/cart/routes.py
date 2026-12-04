"""The cart: add a product from the shop, change a quantity, see the cart, and the cart API."""
from fastapi import APIRouter, Form, Request
from fastapi.responses import RedirectResponse

from app.cart.rules import quantity_problem
from app.cart.store import cart_lines, quantity_in_cart, set_quantity
from app.catalog.store import get_product
from app.checkout.pricing import summary
from app.web import page

router = APIRouter()


def safe_back(back):
    """Only go back to a page of this site."""
    return back if back.startswith("/") and not back.startswith("//") else "/"


@router.post("/cart/add")
def add(request: Request, product_id: int = Form(...), back: str = Form("/")):
    shopper = request.state.shopper
    product = get_product(product_id)
    quantity = quantity_in_cart(shopper, product_id) + 1
    problem = quantity_problem(product, quantity)
    if problem:
        return page(request, "message.html", status_code=400, message=problem, back=safe_back(back))
    set_quantity(shopper, product_id, quantity)
    return RedirectResponse(safe_back(back), status_code=303)


@router.post("/cart/update")
def update(request: Request, product_id: int = Form(...), quantity: int = Form(...)):
    problem = quantity_problem(get_product(product_id), quantity) if quantity > 0 else None
    if problem:
        return page(request, "message.html", status_code=400, message=problem, back="/cart")
    set_quantity(request.state.shopper, product_id, quantity)
    return RedirectResponse("/cart", status_code=303)


@router.get("/cart")
def cart_page(request: Request):
    lines = cart_lines(request.state.shopper)
    return page(request, "cart.html", lines=lines, totals=summary(lines))


@router.get("/api/cart")
def cart_api(request: Request):
    lines = cart_lines(request.state.shopper)
    return {"lines": lines, "totals": summary(lines)}
