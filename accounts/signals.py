from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver
from .models import LoginActivity

@receiver(user_logged_in)
def track_login(sender, request, user, **kwargs):
    ip = get_client_ip(request)
    ua = request.META.get('HTTP_USER_AGENT', '<unknown>')
    LoginActivity.objects.create(user=user, ip_address=ip, user_agent=ua)

def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip
