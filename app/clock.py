"""The app's clock: the time in India, or SHIPKIT_NOW if it is set (the tests set it).
Times are strings like '2026-12-05 19:30:00'."""
import os
from datetime import datetime, timedelta, timezone

FORMAT = "%Y-%m-%d %H:%M:%S"
INDIA = timezone(timedelta(hours=5, minutes=30))   # a fixed offset: servers (and Vercel) run on UTC


def now():
    return os.environ.get("SHIPKIT_NOW") or datetime.now(INDIA).strftime(FORMAT)


def minutes_between(start, end):
    return (datetime.strptime(end, FORMAT) - datetime.strptime(start, FORMAT)).total_seconds() / 60


def clock_time(time):
    """'2026-12-05 19:30:00' as '7:30 pm'."""
    return datetime.strptime(time, FORMAT).strftime("%-I:%M %p").lower()
