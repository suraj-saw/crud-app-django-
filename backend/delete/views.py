from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404, redirect, render

User = get_user_model()


def delete_list(request):
    users = User.objects.all().order_by('id')
    return render(request, 'delete/delete_list.html', {'users': users})


def delete_user(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        user.delete()
        return redirect('retrieve_list')
    return render(request, 'delete/delete_user.html', {'user': user})
