"""The shop's pages: every category on the home page, one category on its own page, and the products API."""
from fastapi import APIRouter, HTTPException, Request

from app.catalog.store import get_category, list_categories, list_products
from app.web import page

router = APIRouter()


def shelves(categories):
    return [{**category, "products": list_products(category["id"])} for category in categories]


@router.get("/")
def home(request: Request):
    return page(request, "shop.html", shelves=shelves(list_categories()), back="/")


@router.get("/c/{slug}")
def category_page(request: Request, slug: str):
    category = get_category(slug)
    if category is None:
        raise HTTPException(404, "No such category")
    return page(request, "shop.html", shelves=shelves([category]), back=f"/c/{slug}")


@router.get("/api/products")
def products_api(category: str | None = None):
    found = get_category(category) if category else None
    if category and found is None:
        raise HTTPException(404, "No such category")
    return list_products(found["id"] if found else None)
