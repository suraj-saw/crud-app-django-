from functools import wraps
from django.conf import settings
from django.shortcuts import redirect
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import InvalidToken, TokenError

_jwt_auth = JWTAuthentication()


def _get_user_from_cookie(request):
    raw_token = request.COOKIES.get(settings.JWT_ACCESS_COOKIE_NAME)
    if not raw_token:
        return None
    validated_token = _jwt_auth.get_validated_token(raw_token)
    return _jwt_auth.get_user(validated_token)


def jwt_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        try:
            user = _get_user_from_cookie(request)
        except (InvalidToken, TokenError):
            user = None

        if user is None:
            return redirect('login')

        request.user = user
        return view_func(request, *args, **kwargs)

    return wrapper


def jwt_optional(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        try:
            user = _get_user_from_cookie(request)
            if user is not None:
                request.user = user
        except (InvalidToken, TokenError):
            pass
        return view_func(request, *args, **kwargs)

    return wrapper
