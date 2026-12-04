"""The FastAPI app: gives every visitor a shopper id, loads the sample groceries into an empty database, and
includes every module's routes. Run it with: uvicorn app.main:app --reload (Vercel finds `app` here by itself)."""
import secrets
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles

from app.cart.routes import router as cart_router
from app.catalog.routes import router as catalog_router
from app.checkout.routes import router as checkout_router
from app.orders.routes import router as orders_router
from app.seed import ensure_seeded

app = FastAPI(title="Shipkit")
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
for router in (catalog_router, cart_router, checkout_router, orders_router):
    app.include_router(router)


@app.middleware("http")
async def shopper_id(request: Request, call_next):
    """Every browser is a shopper with its own id, kept in a cookie: two browsers are two shoppers."""
    ensure_seeded()
    shopper = request.cookies.get("shopper") or f"shopper-{secrets.token_hex(3)}"
    request.state.shopper = shopper
    response = await call_next(request)
    if "shopper" not in request.cookies:
        response.set_cookie("shopper", shopper, httponly=True, samesite="lax")
    return response
