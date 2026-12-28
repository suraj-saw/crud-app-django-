from django.shortcuts import get_object_or_404, redirect, render

from accounts.forms import UserDetailForm
from accounts.models import UserDetail


def update_list(request):
    users = UserDetail.objects.all().order_by('id')
    return render(request, 'update/update_list.html', {'users': users})


def update_user(request, pk):
    user = get_object_or_404(UserDetail, pk=pk)
    if request.method == 'POST':
        form = UserDetailForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('retrieve_list')
    else:
        form = UserDetailForm(instance=user)
    return render(request, 'update/update_user.html', {'form': form, 'user': user})
