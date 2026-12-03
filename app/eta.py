"""Estimated delivery window calculation."""

from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from app.models import DeliveryWindow, ParcelStatus

AMSTERDAM = ZoneInfo("Europe/Amsterdam")
TRANSIT_BUSINESS_DAYS = {"express": 1, "standard": 2}
WINDOW_START, WINDOW_END = time(9, 0), time(18, 0)
LATE_WINDOW_START = time(13, 0)


def add_business_days(start: date, days: int) -> date:
    """Add ``days`` working days (Mon-Fri) to ``start``."""
    current = start
    while days > 0:
        current += timedelta(days=1)
        if current.weekday() < 5:
            days -= 1
    return current


def _window(day: date, start: time, end: time) -> DeliveryWindow:
    return DeliveryWindow(
        start=datetime.combine(day, start, tzinfo=AMSTERDAM),
        end=datetime.combine(day, end, tzinfo=AMSTERDAM),
    )


def estimate_delivery_window(
    service: str, status: ParcelStatus, created_at: datetime, now: datetime
) -> DeliveryWindow | None:
    """Return the expected delivery window, or ``None`` if it can't be estimated.

    - delivered / exception parcels have no estimate
    - out-for-delivery parcels arrive today in the afternoon window
    - otherwise: created date + 1 (express) or 2 (standard) business days
    """
    if status in (ParcelStatus.DELIVERED, ParcelStatus.EXCEPTION):
        return None

    today = now.astimezone(AMSTERDAM).date()
    if status == ParcelStatus.OUT_FOR_DELIVERY:
        return _window(today, LATE_WINDOW_START, WINDOW_END)

    created_day = created_at.astimezone(AMSTERDAM).date()
    day = add_business_days(created_day, TRANSIT_BUSINESS_DAYS[service])
    if day < today:
        day = today if today.weekday() < 5 else add_business_days(today, 1)
    return _window(day, WINDOW_START, WINDOW_END)
