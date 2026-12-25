from django.core.mail import send_mail
from django.conf import settings
import logging
logger = logging.getLogger(__name__)
def send_booking_email(subject, message, recipient_email, **kwargs):
    if kwargs:
        for key, value in kwargs.items():
            message += f"\n{key.replace("_"," ").title()}: {value}"
    if recipient_email:
        try:
            send_mail(
                subject= subject,
                message= message,
                from_email= settings.DEFAULT_FROM_EMAIL,
                recipient_list=[recipient_email],
                fail_silently= False,
            )
        except Exception as e:
            logger.error(f"Failed to send to {recipient_email}: {e}")
def calculate_event_revenue(confirmed_bookings, event_id):
    """Calculate total revenue for a specific event from confirmed bookings."""
    return sum(
        booking.total_price
        for booking in confirmed_bookings
        if booking.event_id == event_id
    )
def get_available_ticket_types(ticket_types, min_quantity = 0):
    """Get available ticket types from confirmed bookings and quantity greaterthan 0."""
    return [
                f"{t.event.title} - {t.name}"
                for t in ticket_types
                if t.available_quantity and t.available_quantity > min_quantity
            ]
def build_revenue_per_event(organizer_events, confirmed_bookings):
    """Build revenue per event for organizer from confirmed bookings."""
    return {
        event.title: calculate_event_revenue(confirmed_bookings, event.id)
        for event in organizer_events
    }
def get_high_value_events(bookings, min_price=50000):
    """Get high value event from bookings above a minumum price."""
    return [f"{booking.event.title}: ({booking.tickets_booked}) tickets"
            for booking in bookings
            if booking.total_price >= min_price and booking.status == "Confirmed"]
def calculate_tickets_per_event(bookings, unique_titles):
    """Caldulate tickets per event for a  same title from unique titles."""
    return {
            title: sum([booking.tickets_booked 
            for booking in bookings if booking.status == "Confirmed" 
            and booking.event.title == title])
            for title in unique_titles
        }
def get_booking_tiers(bookings,vip_threshold=100000):
    """Get booking tiers for a Name of ticket type depending on price."""
    return [
            "VIP Order" if booking.total_price >= vip_threshold else "Standard Order"
            for booking in bookings
            if booking.status == "Confirmed"
        ]
def get_confirmed_event_titles(bookings):
    """Get confirmed event titles from bookings"""
    return [
            booking.event.title 
            for booking in bookings
            if booking.status == "Confirmed"
        ]
def get_bookings_by_event(bookings):
    """Get bookings by event from bookings all by event"""
    return {
            booking.event.title: booking.total_price 
            for booking in bookings 
            if booking.status == "Confirmed"
        }
def get_unique_event_titles(bookings):
    """Get unique event titles from bookings if status confirmed"""
    return list({
            booking.event.title for booking in bookings 
            if booking.status == "Confirmed"
        })