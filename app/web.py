"""Shared web helpers: the Jinja2 templates object with the rupees and clock-time filters, and page(), which
renders a template with what every page needs (the categories and the cart count for the menu bar)."""
from pathlib import Path

from fastapi.templating import Jinja2Templates

from app.cart.store import cart_count
from app.catalog.store import list_categories
from app.clock import clock_time
from app.money import rupees

templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
templates.env.filters["rupees"] = rupees
templates.env.filters["clock_time"] = clock_time


def page(request, name, status_code=200, **context):
    context |= {"categories": list_categories(), "cart_count": cart_count(request.state.shopper)}
    return templates.TemplateResponse(request, name, context, status_code=status_code)
