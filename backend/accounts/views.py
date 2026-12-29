from django.conf import settings
from django.contrib.auth import authenticate, get_user_model
from django.shortcuts import redirect, render
from rest_framework_simplejwt.exceptions import TokenError

from .forms import RegisterForm
from .jwt_utils import (
    blacklist_refresh_token,
    clear_jwt_cookies,
    generate_token_pair,
    rotate_refresh_token,
    set_jwt_cookies,
)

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
            response = redirect('home')
            set_jwt_cookies(response, tokens)
            return response
        error = 'Invalid username or password.'

    return render(request, 'accounts/login.html', {'error': error})


def refresh_view(request):
    raw_refresh = request.COOKIES.get(settings.JWT_REFRESH_COOKIE_NAME)
    if not raw_refresh:
        return redirect('login')

    try:
        tokens = rotate_refresh_token(raw_refresh)
    except (TokenError, User.DoesNotExist):
        response = redirect('login')
        clear_jwt_cookies(response)
        return response

    response = redirect('home')
    set_jwt_cookies(response, tokens)
    return response


def logout_view(request):
    raw_refresh = request.COOKIES.get(settings.JWT_REFRESH_COOKIE_NAME)
    blacklist_refresh_token(raw_refresh)
    response = redirect('login')
    clear_jwt_cookies(response)
    return response
