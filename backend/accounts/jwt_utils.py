# this file create and verifies JWTs

from datetime import datetime, timezone
import jwt
from django.conf import settings


def create_token(user, token_type: str, lifetime) -> str:
    now = datetime.now(timezone.utc)
    payload = {
        'sub': str(user.pk),     # Subject: who the token belongs to
        'type': token_type,      # 'access' or 'refresh'
        'iat': now,              # Issued At
        'exp': now + lifetime,   # Expiration Time (PyJWT checks this automatically)
    }
    return jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )


def generate_token_pair(user) -> dict:
    return {
        'access': create_token(user, 'access', settings.JWT_ACCESS_TOKEN_LIFETIME),
        'refresh': create_token(user, 'refresh', settings.JWT_REFRESH_TOKEN_LIFETIME),
    }


def decode_token(token: str, expected_type: str) -> dict:
    payload = jwt.decode(
        token,
        settings.JWT_SECRET_KEY,
        algorithms=[settings.JWT_ALGORITHM],  # Always whitelist algorithms!
    )
    if payload.get('type') != expected_type:
        raise jwt.InvalidTokenError(f'Expected {expected_type} token')
    return payload


def set_jwt_cookies(response, tokens: dict) -> None:
    response.set_cookie(
        key=settings.JWT_ACCESS_COOKIE_NAME,
        value=tokens['access'],
        max_age=int(settings.JWT_ACCESS_TOKEN_LIFETIME.total_seconds()),
        httponly=True,                  # JS cannot read it (XSS protection)
        secure=settings.JWT_COOKIE_SECURE,
        samesite='Lax',                 # Basic CSRF protection for cookies
    )
    response.set_cookie(
        key=settings.JWT_REFRESH_COOKIE_NAME,
        value=tokens['refresh'],
        max_age=int(settings.JWT_REFRESH_TOKEN_LIFETIME.total_seconds()),
        httponly=True,
        secure=settings.JWT_COOKIE_SECURE,
        samesite='Lax',
    )

def clear_jwt_cookies(response) -> None:
    response.delete_cookie(settings.JWT_ACCESS_COOKIE_NAME)
    response.delete_cookie(settings.JWT_REFRESH_COOKIE_NAME)