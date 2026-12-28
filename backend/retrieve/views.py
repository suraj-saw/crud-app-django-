from django.shortcuts import get_object_or_404, render

from accounts.models import UserDetail


def user_list(request):
    users = UserDetail.objects.all().order_by('id')
    return render(request, 'retrieve/user_list.html', {'users': users})


def user_detail(request, pk):
    user = get_object_or_404(UserDetail, pk=pk)
    return render(request, 'retrieve/user_detail.html', {'user': user})
