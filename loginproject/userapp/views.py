from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.


def home(request):
    return render(request, 'home.html')

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Login Successfull")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid Username or Password")
    
    return render(request, 'login.html')

@login_required

def dashboard(request):
    return render(request, 'dashboard.html')

def user_logout(request):
    logout(request)
    messages.info(request, "Logout Successfull")
    return redirect('login')