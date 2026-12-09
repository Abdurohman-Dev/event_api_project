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
