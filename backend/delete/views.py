from django.shortcuts import get_object_or_404, redirect, render

from accounts.models import UserProfile


def delete_list(request):
    profiles = UserProfile.objects.all().order_by('id')
    return render(request, 'delete/delete_list.html', {'profiles': profiles})


def delete_user(request, pk):
    profile = get_object_or_404(UserProfile, pk=pk)
    if request.method == 'POST':
        profile.delete()
        return redirect('retrieve_list')
    return render(request, 'delete/delete_user.html', {'profile': profile})
