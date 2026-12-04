# Shipkit

The quick commerce app that delivers groceries in minutes: pick groceries by category, add them to the cart, check out with a delivery address, and watch the order go from placed to packed to out for delivery to delivered, in 10 minutes. FastAPI, SQLite and HTML pages with a little JavaScript, Python 3.12. Nothing is charged or delivered for real.

## Run it

```
python3.12 -m venv venv && source venv/bin/activate      # Windows: py -3.12 -m venv venv, then venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload      # then open http://127.0.0.1:8000 (the sample groceries load by themselves)
python -m pytest -q                # the tests use their own temporary database
python -m app.seed                 # start again from the sample groceries
```

## Where things are

Each feature has its own folder in `app/`: `catalog` (categories and products), `cart`, `checkout` (the bill and placing the order) and `orders` (an order's status). `app/settings.py` has the fees and the delivery timeline. Money is always stored as whole paise. The pages are in `app/templates/`; the order page's script, which asks for the order's status every few seconds, is `app/static/order.js`.

## Preview links on Vercel

Vercel finds the FastAPI `app` in `app/main.py` by itself, and reads the Python version from `.python-version`. Once the repository is imported into Vercel, every pull request gets its own preview link, and main is the production site. In the Vercel project's Environment Variables, set `SHIPKIT_PAYMENT_KEY` to a made-up value such as `pay_test_123`: it stands for a real secret, so never use one you use anywhere else. On Vercel the database lives in `/tmp` and starts from the sample groceries, so every preview starts the same.


