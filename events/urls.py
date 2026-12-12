from .views import (
    EventDetailView,EventListCreateView,
    BookingListCreateView, UserProfileView, 
    BookingCancelView,
    UserHostedEventsView, UserBookingsView, OrganizerAnalyticsView, BookingSummaryView,
    RegisterView)
from django.urls import path

urlpatterns = [
    path('events/', EventListCreateView.as_view(), name='event-list'),
    path('events/<int:pk>/',EventDetailView.as_view() , name='event-detail'),
    path('bookings/', BookingListCreateView.as_view(), name= 'bookings'),
    path('profile/', UserProfileView.as_view(), name= 'user-profile'),
    path('bookings/<int:pk>/cancel/', BookingCancelView.as_view(), name='booking-cancel'),
    path('events/my-events/', UserHostedEventsView.as_view(), name='my-events'),
    path('bookings/my-bookings/', UserBookingsView.as_view(), name='my-bookings'),
    path('register/', RegisterView.as_view(), name= 'register'),
    path('analytics/', OrganizerAnalyticsView.as_view(), name='organizer-analytics'),
    path('bookings/my-summary/', BookingSummaryView.as_view(), name='booking-summary'),
]