"""Paying for an order through the payment gateway, with the gateway's secret key. Shipkit only pretends:
nothing is charged, but the key is treated like a real secret, so it comes from the environment and never from
the code (on Vercel, from the project's environment variables)."""
import os
import secrets


def charge(paise):
    """Pretend to charge the shopper. Returns the gateway's reference for the payment ('test' with no key)."""
    mode = "live" if os.environ.get("SHIPKIT_PAYMENT_KEY") else "test"
    return f"pay_{mode}_{secrets.token_hex(4)}"
