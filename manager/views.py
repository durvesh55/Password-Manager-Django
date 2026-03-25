

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import PasswordEntry
from .utils import encrypt_password, decrypt_password

@login_required
def dashboard(request):
    if request.method == 'POST':
        PasswordEntry.objects.create(
            user=request.user,
            website=request.POST.get('website'),
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        return redirect('dashboard')

    data = PasswordEntry.objects.filter(user=request.user)
    return render(request, 'dashboard.html', {'data': data})


@login_required
def delete_password(request, id):
    PasswordEntry.objects.get(id=id).delete()
    return redirect('dashboard')