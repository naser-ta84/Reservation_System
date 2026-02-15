from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import UserRegisterForm,UserLoginForm

def user_register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'به مرکز رزرو خوش امدید')
            return redirect('home')

    form = UserRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'{user.first_name} عزیز، خوش آمدی!')
            return redirect('home')
        else:
            messages.error(request,'اطلاعات کاربری نادرست است')
    else:
        form = UserLoginForm()

    return render(request, 'accounts/login.html', {'form': form})

def user_logout(request):
    logout(request)
    messages.success(request, 'با موفقیت از حساب خود خارج شدید. به امید دیدار مجدد!')
    return redirect('login')