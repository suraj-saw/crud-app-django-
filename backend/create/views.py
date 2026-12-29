from django.shortcuts import redirect, render

from accounts.forms import UserForm


def create_user(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('retrieve_list')
    else:
        form = UserForm()
    return render(request, 'create/create_user.html', {'form': form})
