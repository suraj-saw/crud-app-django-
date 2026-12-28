from django.shortcuts import get_object_or_404, redirect, render

from accounts.models import UserDetail


def delete_list(request):
    users = UserDetail.objects.all().order_by('id')
    return render(request, 'delete/delete_list.html', {'users': users})


def delete_user(request, pk):
    user = get_object_or_404(UserDetail, pk=pk)
    if request.method == 'POST':
        user.delete()
        return redirect('retrieve_list')
    return render(request, 'delete/delete_user.html', {'user': user})
