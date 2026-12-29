from django.shortcuts import redirect, render

from accounts.decorators import jwt_required
from accounts.forms import UserProfileForm


@jwt_required
def create_user(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.created_by = request.user
            profile.save()
            return redirect('home')
    else:
        form = UserProfileForm()

    return render(request, 'create/create_user.html', {'form': form})
