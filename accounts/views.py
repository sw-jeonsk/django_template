from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import User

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
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        name = request.POST.get('name')

        # Validate form data
        if not (username and email and password1 and password2 and name):
            messages.error(request, '모든 필드를 입력해주세요.')
            return render(request, 'accounts/register.html')

        if password1 != password2:
            messages.error(request, '비밀번호가 일치하지 않습니다.')
            return render(request, 'accounts/register.html')

        # Check if username or email already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, '이미 사용 중인 사용자 이름입니다.')
            return render(request, 'accounts/register.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, '이미 사용 중인 이메일입니다.')
            return render(request, 'accounts/register.html')

        # Create new user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1,
            first_name=name
        )

        # Log in the user
        login(request, user)
        messages.success(request, '회원가입이 완료되었습니다!')
        return redirect('dashboard:index')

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
