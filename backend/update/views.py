from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import jwt_required
from accounts.forms import UserProfileForm
from accounts.models import UserProfile


@jwt_required
def update_list(request):
    if request.user.is_superuser:
        profiles = UserProfile.objects.all().order_by('id')
    else:
        profiles = UserProfile.objects.filter(created_by=request.user).order_by('id')
    return render(request, 'update/update_list.html', {'profiles': profiles})


@jwt_required
def update_user(request, pk):
    queryset = UserProfile.objects.all() if request.user.is_superuser else UserProfile.objects.filter(created_by=request.user)
    profile = get_object_or_404(queryset, pk=pk)
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('retrieve_list')
    else:
        form = UserProfileForm(instance=profile)
    return render(request, 'update/update_user.html', {'form': form, 'profile': profile})
