"""Where an order is: placed, packed, out for delivery or delivered, from the minutes since it was placed."""
from app.clock import minutes_between
from app.settings import DELIVERY_MINUTES, STAGES


def status_at(created_at, time):
    """The order's status at this time, and the whole minutes left until it arrives."""
    minutes = minutes_between(created_at, time)
    stage = [name for start, name in STAGES if minutes >= start][-1] if minutes >= 0 else STAGES[0][1]
    return {"stage": stage, "minutes_left": max(0, int(DELIVERY_MINUTES - minutes + 0.999))}
