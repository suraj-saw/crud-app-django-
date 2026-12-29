from django.shortcuts import render

from accounts.models import UserProfile


def user_list(request):
    profiles = UserProfile.objects.all().order_by('id')
    return render(request, 'retrieve/user_list.html', {'profiles': profiles})
