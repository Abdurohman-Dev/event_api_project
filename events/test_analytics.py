import pytest 
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model
from events.models import Booking, Event, TicketType, UserProfile
from django.urls import reverse
from django.core import mail
User = get_user_model()

@pytest.mark.django_db
def test_organizer_can_view_analytics():
    org = User.objects.create_user(username="abdurohman", password="abdu1234")
    attendee = User.objects.create_user(username="abduselam", password="abdu1234")
    UserProfile.objects.update_or_create(user=org, defaults={'role': 'Organizer'})
    event = Event.objects.create(
        title = "Python Meetup",
        description = "Community meetup", 
        location = "semera", 
        date_time= "2026-11-20T10:00:00Z",
        category = "Tech", 
        organizer = org
    )
    ticket = TicketType.objects.create(
        event = event,
        name = "VIP", 
        price = "100.00", 
        total_quantity = 10,
    )
    Booking.objects.create(user=attendee, event=event, ticket_type=ticket,tickets_booked=2,total_price=200,status='Confirmed')
    Booking.objects.create(user=attendee, event=event, ticket_type=ticket,tickets_booked=5,total_price=500,status='Cancelled')

    client = APIClient()
    client.force_authenticate(user = org)
    url = reverse('organizer-analytics')
    response = client.get(url)

    assert response.status_code == 200
    assert response.data['total_events'] == 1
    assert response.data['total_tickets_sold'] == 2
    assert response.data['total_revenue'] == 200
    assert response.data['remaining_tickets'] == 10

    client.force_authenticate(user = attendee)
    response = client.get(url)

    assert response.status_code == 403

@pytest.mark.django_db
def test_new_organizer_gets_analytics():
    org = User.objects.create_user(username="abdurohman", password="abdu1234")
    UserProfile.objects.update_or_create(user=org, defaults={'role': 'Organizer'})

    client = APIClient()
    client.force_authenticate(user = org)
    url = reverse('organizer-analytics')
    response = client.get(url)

    assert response.status_code == 200
    assert response.data['total_revenue'] == 0