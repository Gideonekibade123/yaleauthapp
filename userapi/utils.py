from django.core.mail import send_mail
from django.conf import settings

def send_email(email, username):
    subject = "Welcome new yale user"
    body = f'''
               welcome {username} to my app
            '''
    send_mail(
        subject,
        body,
        settings.EMAIL_HOST_USER,
        [email],
        fail_silently=False,
    )
