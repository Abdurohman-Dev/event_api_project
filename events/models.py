from django.db import models
from django.contrib.auth.models import User
class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('Organizer', 'Organizer'),
        ('Attendee', 'Attendee'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    role= models.CharField(max_length=20 ,choices=ROLE_CHOICES, default='Attendee')
    phone_number = models.CharField(max_length=15, blank=True,)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s Profile ({self.role})"

class Event(models.Model):
    CATEGORY_CHOICES=[
        ('Conference', 'Conference'),
        ('Workshop', 'Workshop'),
        ('Concert', 'Concert'),
        ('Tech', 'Tech'),
    ]
    title = models.CharField(max_length=50)
    description = models.TextField()
    location = models.CharField(max_length=20)
    date_time = models.DateTimeField()
    category = models.CharField(max_length=25, choices=CATEGORY_CHOICES)
    organizer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='events')

    def __str__(self):
        return f"{self.title}"
    
    def get_ticket_names(self):
        return [ticket.name for ticket in self.ticket_type.all()]

    def get_available_ticket_names(self) -> list:
        return [ticket.name for ticket in self.ticket_type.all() if ticket.available_quantity > 0]

    def get_ticket_availability(self):
        return {
            ticket.name: ticket.available_quantity 
            for ticket in self.ticket_type.all()
        }
    def get_available_ticket_prices(self) -> dict:
        return {
            ticket.name: float(ticket.price) 
            for ticket in self.ticket_type.all() 
            if ticket.available_quantity > 0
        }

class TicketType(models.Model):
    NAME_CHOICES = [
        ("VIP", 'VIP'),
        ("Regular", "Regular"),
        ("V.VIP", "V.VIP"),
    ]
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='ticket_type')
    name = models.CharField(max_length=15, choices=NAME_CHOICES, default='Regular')
    price = models.DecimalField(max_digits=6, decimal_places=2)
    total_quantity = models.IntegerField()
    available_quantity = models.IntegerField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.pk or self.available_quantity is None:
            self.available_quantity = self.total_quantity
        super().save(*args, **kwargs)
    def __str__(self):
        return f"{self.event.title} - {self.name} (${self.price})"
class Booking(models.Model):
    STATUS_CHOICES=[
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='bookings')
    event = models.ForeignKey(Event, on_delete=models.CASCADE, null=True, related_name='event_bookings')
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    ticket_type = models.ForeignKey(TicketType, on_delete=models.CASCADE, null=True, blank=True, related_name='bookings')
    tickets_booked = models.IntegerField(default= 1)
    booking_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20 , choices=STATUS_CHOICES, default='Confirmed')

    def __str__(self):
        return f"Booking by {self.user.username} - {self.status}"