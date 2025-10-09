from django.http import JsonResponse

from core.models import User


class AuthMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path
        # Skip public auth endpoints
        if path.startswith("/api/auth/"):
            return self.get_response(request)

        # Get token from header
        token = request.headers.get("Authorization")
        if not token:
            return JsonResponse({"detail": "Authentication credentials were not provided."}, status=401)

        try:
            user = User.objects.get(api_token=token)
            request.user = user
        except User.DoesNotExist:
            return JsonResponse({"detail": "Invalid token."}, status=401)

        return self.get_response(request)