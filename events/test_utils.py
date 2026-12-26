from .utils import calculate_event_revenue
from types import SimpleNamespace
def test_calculate_event_revenue():
    bookings = [
        SimpleNamespace(event_id=1, total_price=1000),
        SimpleNamespace(event_id=1, total_price=500),
        SimpleNamespace(event_id=2, total_price=2000)
    ]
    result = calculate_event_revenue(bookings, event_id=1)
    assert result == 1500