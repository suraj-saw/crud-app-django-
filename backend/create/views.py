from django.shortcuts import redirect, render

from accounts.forms import UserDetailForm


def create_user(request):
    if request.method == 'POST':
        form = UserDetailForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('retrieve_list')
    else:
        form = UserDetailForm()
    return render(request, 'create/create_user.html', {'form': form})
