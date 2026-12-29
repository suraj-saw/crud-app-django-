from django.shortcuts import redirect, render

from accounts.forms import UserProfileForm


def create_user(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = UserProfileForm()

    return render(request, 'create/create_user.html', {'form': form})
