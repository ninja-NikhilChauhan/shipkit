"""The shopper's orders: the list, one order with its status (the page asks the API for news every few seconds),
and the order status API."""
from fastapi import APIRouter, HTTPException, Request

from app.clock import now
from app.orders.status import status_at
from app.orders.store import get_order, list_orders
from app.web import page

router = APIRouter()


def find(order_id, request):
    order = get_order(order_id, request.state.shopper)
    if order is None:
        raise HTTPException(404, "No such order")
    return order


@router.get("/orders")
def orders_page(request: Request):
    orders = [{**order, "status": status_at(order["created_at"], now())} for order in list_orders(request.state.shopper)]
    return page(request, "orders.html", orders=orders)


@router.get("/orders/{order_id}")
def order_page(request: Request, order_id: int):
    order = find(order_id, request)
    return page(request, "order.html", order=order, status=status_at(order["created_at"], now()))


@router.get("/api/orders/{order_id}")
def order_api(request: Request, order_id: int):
    order = find(order_id, request)
    return {"id": order["id"], "total_paise": order["total_paise"], **status_at(order["created_at"], now())}
