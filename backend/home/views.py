from django.shortcuts import render

from accounts.decorators import jwt_optional


@jwt_optional
def home_view(request):
    return render(request, 'home/home.html')
