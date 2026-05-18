from django.shortcuts import redirect

class AdminAccessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith('/admin/'):
            # Allow staff OR superuser
            if not request.user.is_authenticated or (not request.user.is_staff and not request.user.is_superuser):
                return redirect('/')  # redirect normal users

        return self.get_response(request)
