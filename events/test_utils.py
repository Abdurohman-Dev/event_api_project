from .utils import (
    calculate_event_revenue,
    get_available_ticket_types,
    build_revenue_per_event,
    get_high_value_events,
)
from types import SimpleNamespace
def test_calculate_event_revenue():
    bookings = [
        SimpleNamespace(event_id=1, total_price=1000),
        SimpleNamespace(event_id=1, total_price=500),
        SimpleNamespace(event_id=2, total_price=2000)
    ]
    result = calculate_event_revenue(bookings, event_id=1)
    assert result == 1500
def test_get_available_ticket_type():
    ticket_types = [
        SimpleNamespace(
            event=SimpleNamespace(title="Django Workshop"),
            name="Regular",
            available_quantity=5,
        ),
        SimpleNamespace(
            event=SimpleNamespace(title="Django Workshop"),
            name="VIP",
            available_quantity=0,
        )
    ]
    result = get_available_ticket_types(ticket_types)
    assert result == ["Django Workshop - Regular"]
def test_build_revenue_per_event():
    organizer_events = [
        SimpleNamespace(id=1, title="Tech conf"),
        SimpleNamespace(id=2, title="Music Fest")
    ]
    confirmed_bookings = [
        SimpleNamespace(event_id=1, total_price=1000),
        SimpleNamespace(event_id=1, total_price=500),
        SimpleNamespace(event_id=2, total_price=2000)
    ]
    result = build_revenue_per_event(organizer_events, confirmed_bookings)
    assert result ==  {'Tech conf': 1500, 'Music Fest': 2000}
def test_get_high_value_events():
    bookings = [
        SimpleNamespace(
            event=SimpleNamespace(title="Tech conf"),
            tickets_booked=2,
            total_price=60000,
            status="Confirmed",
        ),
        SimpleNamespace(
            event=SimpleNamespace(title="Music Fest"),
            tickets_booked=1,
            total_price=30000,
            status="Confirmed",
        ),
        SimpleNamespace(
            event=SimpleNamespace(title="Football Watch"),
            tickets_booked=3,
            total_price=70000,
            status="Pending",
        ),
    ]
    result = get_high_value_events(bookings)
    assert result == ["Tech conf: (2) tickets"]