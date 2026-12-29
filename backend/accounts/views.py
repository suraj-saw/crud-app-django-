import jwt
from django.conf import settings
from django.contrib.auth import authenticate, get_user_model
from django.shortcuts import redirect, render
from .jwt_utils import (
    clear_jwt_cookies,
    decode_token,
    generate_token_pair,
    set_jwt_cookies,
)
from .forms import RegisterForm

User = get_user_model()


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            tokens = generate_token_pair(user)
            response = redirect('home')
            set_jwt_cookies(response, tokens)
            return response
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            tokens = generate_token_pair(user)
            response = redirect('home')  # adjust if your home URL name differs
            set_jwt_cookies(response, tokens)
            return response
        error = 'Invalid username or password.'

    return render(request, 'accounts/login.html', {'error': error})


def refresh_view(request):
    refresh_token = request.COOKIES.get(settings.JWT_REFRESH_COOKIE_NAME)
    if not refresh_token:
        return redirect('login')

    try:
        payload = decode_token(refresh_token, expected_type='refresh')
        user = User.objects.get(pk=payload['sub'])
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError, User.DoesNotExist):
        response = redirect('login')
        clear_jwt_cookies(response)
        return response

    tokens = generate_token_pair(user)  # Issues new access + rotated refresh token
    response = redirect('home')
    set_jwt_cookies(response, tokens)
    return response


def logout_view(request):
    response = redirect('login')
    clear_jwt_cookies(response)
    return response
