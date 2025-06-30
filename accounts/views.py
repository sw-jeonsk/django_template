from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def login_view(request):
    """
    Handle user login
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('dashboard:index')
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'accounts/login.html')

def register_view(request):
    """
    Handle user registration
    """
    if request.method == 'POST':
        # Add registration logic here
        pass
    
    return render(request, 'accounts/register.html')

def logout_view(request):
    """
    Handle user logout
    """
    logout(request)
    return redirect('accounts:login')

@login_required
def profile_view(request):
    """
    Display and update user profile
    """
    return render(request, 'accounts/profile.html')