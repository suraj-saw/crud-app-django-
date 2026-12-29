from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import jwt_required
from accounts.models import UserProfile


@jwt_required
def delete_list(request):
    if request.user.is_superuser:
        profiles = UserProfile.objects.all().order_by('id')
    else:
        profiles = UserProfile.objects.filter(created_by=request.user).order_by('id')
    return render(request, 'delete/delete_list.html', {'profiles': profiles})


@jwt_required
def delete_user(request, pk):
    queryset = UserProfile.objects.all() if request.user.is_superuser else UserProfile.objects.filter(created_by=request.user)
    profile = get_object_or_404(queryset, pk=pk)
    if request.method == 'POST':
        # Deletes only the profile details; the User registration remains intact.
        profile.delete()
        return redirect('retrieve_list')
    return render(request, 'delete/delete_user.html', {'profile': profile})
