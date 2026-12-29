from django.shortcuts import render

from accounts.decorators import jwt_required
from accounts.models import UserProfile


@jwt_required
def user_list(request):
    if request.user.is_superuser:
        profiles = UserProfile.objects.all().order_by('id')
    else:
        profiles = UserProfile.objects.filter(created_by=request.user).order_by('id')
    return render(request, 'retrieve/user_list.html', {'profiles': profiles})
