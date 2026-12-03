from datetime import UTC, date, datetime

import pytest

from app.eta import add_business_days, estimate_delivery_window
from app.models import ParcelStatus

MONDAY = datetime(2026, 12, 7, 10, 0, tzinfo=UTC)
FRIDAY = datetime(2026, 12, 11, 10, 0, tzinfo=UTC)


@pytest.mark.parametrize(
    ("start", "days", "expected"),
    [
        (date(2026, 12, 7), 1, date(2026, 12, 8)),  # Mon -> Tue
        (date(2026, 12, 11), 1, date(2026, 12, 14)),  # Fri -> Mon
        (date(2026, 12, 11), 2, date(2026, 12, 15)),  # Fri -> Tue
        (date(2026, 12, 12), 1, date(2026, 12, 14)),  # Sat -> Mon
    ],
)
def test_add_business_days_skips_weekends(start, days, expected):
    assert add_business_days(start, days) == expected


def test_standard_parcel_takes_two_business_days():
    window = estimate_delivery_window("standard", ParcelStatus.REGISTERED, MONDAY, MONDAY)
    assert window.start.date() == date(2026, 12, 9)
    assert (window.start.hour, window.end.hour) == (9, 18)


def test_express_parcel_created_friday_arrives_monday():
    window = estimate_delivery_window("express", ParcelStatus.IN_TRANSIT, FRIDAY, FRIDAY)
    assert window.start.date() == date(2026, 12, 14)


def test_out_for_delivery_arrives_this_afternoon():
    window = estimate_delivery_window("standard", ParcelStatus.OUT_FOR_DELIVERY, MONDAY, FRIDAY)
    assert window.start.date() == date(2026, 12, 11)
    assert window.start.hour == 13


def test_overdue_parcel_is_never_estimated_in_the_past():
    window = estimate_delivery_window("standard", ParcelStatus.IN_TRANSIT, MONDAY, FRIDAY)
    assert window.start.date() == date(2026, 12, 11)


@pytest.mark.parametrize("status", [ParcelStatus.DELIVERED, ParcelStatus.EXCEPTION])
def test_no_estimate_for_final_or_exception_states(status):
    assert estimate_delivery_window("standard", status, MONDAY, MONDAY) is None


def test_api_includes_estimated_delivery(client):
    in_transit = client.get("/api/parcels/DF100000003NL").json()
    delivered = client.get("/api/parcels/DF100000001NL").json()
    assert in_transit["estimated_delivery"]["start"] < in_transit["estimated_delivery"]["end"]
    assert delivered["estimated_delivery"] is None
