#from django.shortcuts import render

# Create your views here.
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import BankAccount

def register(request):
    if request.method == 'POST':
        user = User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        BankAccount.objects.create(user=user, account_type='Savings')
        return redirect('login')
    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            if user.is_active:
                login(request, user)
                return redirect('dashboard')
            else:
                messages.error(request, "Your account is inactive.")
        else:
            # Determine specific error
            from django.contrib.auth.models import User
            if User.objects.filter(username=username).exists():
                messages.error(request, "Incorrect password.")
            else:
                messages.error(request, "Username does not exist.")
    return render(request, 'login.html')

@login_required
def dashboard(request):
    account = BankAccount.objects.get(user=request.user)
    return render(request, 'dashboard.html', {'account': account})

def logout_view(request):
    logout(request)
    return redirect('login')
