from django.http import JsonResponse
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework_simplejwt.exceptions import TokenError, InvalidToken
from django.contrib.auth import get_user_model

User=get_user_model()

EXEMPT_ROUTES=[
    '/',
    '/api/auth/register/',
    '/api/auth/login/',
    '/api/auth/token/refresh/',
    '/admin/',
]

class JWTAuthenticationMiddleware:
    """
    Middleware that verifies JWT token on every protected request.
    Attaches user to request if token is valid.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Skip exempt routes
        if any(request.path.startswith(route) for route in EXEMPT_ROUTES):
            return self.get_response(request)

        auth_header = request.headers.get('Authorization', '')

        if not auth_header.startswith('Bearer '):
            return JsonResponse(
                {"error": "Authentication credentials were not provided."},
                status=401
            )

        token_str = auth_header.split(' ')[1]
        try:
            token = AccessToken(token_str)
            user_id =token['user_id']
            user =User.objects.get(id=user_id)

            if not user.is_active:
                return JsonResponse(
                    {"error":"This account has been deactivated"},
                    status=403
                )
            request.user =user
        except (TokenError, InvalidToken):
            return JsonResponse(
                {"error":"Token is invalid or experied."},
                status=401
            )
        except User.DoesNotExist:
            return JsonResponse(
                {"error":"User associated with this token no longer exists."},
                status=401
            )
        return self.get_response(request)