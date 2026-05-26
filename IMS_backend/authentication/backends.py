from django.utils import timezone
from datetime import timedelta
from rest_framework_simplejwt. authentication import JWTAuthentication
from rest_framework.exceptions import AuthenticationFailed


class InactivityJWTAuthentication(JWTAuthentication):
    def get_user(self, validated_token):
        user= super().get_user(validated_token)

        if user.last_login:
            inactivity_limit =timedelta(days=60)

            if timezone.now()-user.last_login > inactivity_limit:
                raise AuthenticationFailed("Session expired due to inactivity !! PLease LOGIN again!!!!!")


        return user      