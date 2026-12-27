from .utils import (
    calculate_event_revenue,
    get_available_ticket_types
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