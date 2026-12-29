from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404, redirect, render

from accounts.forms import UserForm

User = get_user_model()


def update_list(request):
    users = User.objects.all().order_by('id')
    return render(request, 'update/update_list.html', {'users': users})


def update_user(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('retrieve_list')
    else:
        form = UserForm(instance=user)
    return render(request, 'update/update_user.html', {'form': form, 'user': user})
