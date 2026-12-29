from django.contrib.auth import get_user_model
from django.shortcuts import render

User = get_user_model()


def user_list(request):
    users = User.objects.all().order_by('id')
    return render(request, 'retrieve/user_list.html', {'users': users})
