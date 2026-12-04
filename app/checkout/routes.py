"""Checkout: the bill and the delivery details, then placing the order."""
import re

from fastapi import APIRouter, Form, Request
from fastapi.responses import RedirectResponse

from app.cart.store import cart_lines
from app.checkout.payment import charge
from app.checkout.pricing import summary
from app.orders.store import OutOfStock, place_order
from app.web import page

router = APIRouter()


def details_problem(name, phone, address):
    """Why the delivery details cannot be used, or None."""
    if not name.strip():
        return "Please enter your name."
    if not re.fullmatch(r"[6-9]\d{9}", phone.strip()):
        return "Please enter a 10-digit mobile number."
    if len(address.strip()) < 10:
        return "Please enter the full delivery address."
    return None


@router.get("/checkout")
def checkout_page(request: Request):
    lines = cart_lines(request.state.shopper)
    if not lines:
        return RedirectResponse("/cart", status_code=303)
    return page(request, "checkout.html", lines=lines, totals=summary(lines), problem=None, form={})


@router.post("/checkout")
def place(request: Request, name: str = Form(""), phone: str = Form(""), address: str = Form("")):
    shopper = request.state.shopper
    lines = cart_lines(shopper)
    if not lines:
        return RedirectResponse("/cart", status_code=303)
    form = {"name": name, "phone": phone, "address": address}
    problem = details_problem(name, phone, address)
    if problem is None:
        try:
            charge(summary(lines)["total"])
            order_id = place_order(shopper, lines, summary(lines), name.strip(), phone.strip(), address.strip())
            return RedirectResponse(f"/orders/{order_id}", status_code=303)
        except OutOfStock as e:
            problem = str(e)
    return page(request, "checkout.html", status_code=400, lines=lines, totals=summary(lines), problem=problem,
                form=form)
