from django.conf import settings
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model


def generate_token_pair(user) -> dict:
    refresh = RefreshToken.for_user(user)
    return {
        'access': str(refresh.access_token),
        'refresh': str(refresh),
    }


def rotate_refresh_token(raw_refresh: str) -> dict:
    old_refresh = RefreshToken(raw_refresh)
    user_id = old_refresh[settings.SIMPLE_JWT.get('USER_ID_CLAIM', 'user_id')]
    
    user = get_user_model().objects.get(pk=user_id)

    if settings.SIMPLE_JWT.get('ROTATE_REFRESH_TOKENS'):
        if settings.SIMPLE_JWT.get('BLACKLIST_AFTER_ROTATION'):
            old_refresh.blacklist()
        return generate_token_pair(user)

    return {
        'access': str(old_refresh.access_token),
        'refresh': raw_refresh,
    }


def blacklist_refresh_token(raw_refresh: str | None) -> None:
    if not raw_refresh:
        return
    try:
        RefreshToken(raw_refresh).blacklist()
    except TokenError:
        pass


def set_jwt_cookies(response, tokens: dict) -> None:
    access_lifetime = settings.SIMPLE_JWT['ACCESS_TOKEN_LIFETIME']
    refresh_lifetime = settings.SIMPLE_JWT['REFRESH_TOKEN_LIFETIME']

    response.set_cookie(
        key=settings.JWT_ACCESS_COOKIE_NAME,
        value=tokens['access'],
        max_age=int(access_lifetime.total_seconds()),
        httponly=True,
        secure=settings.JWT_COOKIE_SECURE,
        samesite='Lax',
    )
    response.set_cookie(
        key=settings.JWT_REFRESH_COOKIE_NAME,
        value=tokens['refresh'],
        max_age=int(refresh_lifetime.total_seconds()),
        httponly=True,
        secure=settings.JWT_COOKIE_SECURE,
        samesite='Lax',
    )


def clear_jwt_cookies(response) -> None:
    response.delete_cookie(settings.JWT_ACCESS_COOKIE_NAME)
    response.delete_cookie(settings.JWT_REFRESH_COOKIE_NAME)
