from django.shortcuts import get_object_or_404, redirect, render

from accounts.forms import UserProfileForm
from accounts.models import UserProfile


def update_list(request):
    profiles = UserProfile.objects.all().order_by('id')
    return render(request, 'update/update_list.html', {'profiles': profiles})


def update_user(request, pk):
    profile = get_object_or_404(UserProfile, pk=pk)
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('retrieve_list')
    else:
        form = UserProfileForm(instance=profile)
    return render(request, 'update/update_user.html', {'form': form, 'profile': profile})
