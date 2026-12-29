from functools import wraps
import jwt
from django.conf import settings
from django.contrib.auth import get_user_model
from django.shortcuts import redirect
from .jwt_utils import decode_token

User = get_user_model()


def jwt_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        token = request.COOKIES.get(settings.JWT_ACCESS_COOKIE_NAME)
        if not token:
            return redirect('login')

        try:
            payload = decode_token(token, expected_type='access')
            user = User.objects.get(pk=payload['sub'])
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError, User.DoesNotExist):
            return redirect('login')

        request.user = user
        return view_func(request, *args, **kwargs)

    return wrapper


def jwt_optional(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        token = request.COOKIES.get(settings.JWT_ACCESS_COOKIE_NAME)
        if token:
            try:
                payload = decode_token(token, expected_type='access')
                request.user = User.objects.get(pk=payload['sub'])
            except (jwt.ExpiredSignatureError, jwt.InvalidTokenError, User.DoesNotExist):
                pass
        return view_func(request, *args, **kwargs)

    return wrapper