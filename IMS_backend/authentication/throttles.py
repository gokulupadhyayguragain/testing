from rest_framework.throttling import AnonRateThrottle, UserRateThrottle

class LoginRateThrottle(AnonRateThrottle):
    """
    Limits login attempts: 5 per minute for anonymous users.
    """
    scope='login'


class RegisterRateThrottle(AnonRateThrottle):
    """
    Limits registration attempts: 3 per minute.
    """
    scope='register'

class UserBurstRateThrottle(UserRateThrottle):
    """
    Susttation limit for authenticated users: 1000 per day.
    """
    scope='user_sustained'

class UserSustainedRateThrottle(UserRateThrottle):
    """
    Sustained limit for authenticated users: 1000 per day.
    """
    scope = 'user_sustained'

