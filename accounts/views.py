from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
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
#otp-code login view

#1)request
from .models import OtpCode, User
from .utils import send_otp_code
from .forms import OtpRequestForm
import random

def user_login_otp(request):
    if request.method == 'POST':
        form = OtpRequestForm(request.POST)
        if form.is_valid():
            phone_number = form.cleaned_data['phone_number']

            if User.objects.filter(phone_number=phone_number).exists():
                OtpCode.objects.filter(phone_number=phone_number).delete()

                random_code = random.randint(100000, 999999)

                OtpCode.objects.create(phone_number=phone_number, code=random_code)

                send_otp_code(phone_number, random_code)

                request.session['user_phone_number'] = phone_number
                messages.success(request, 'کد تایید ارسال شد')
                return redirect('verify_otp')

            else:
                messages.error(request, 'ابتدا باید ثبت‌نام کنید')
                return redirect('register')
    else:
        form = OtpRequestForm()

    return render(request, 'accounts/login_otp.html', {'form': form})

#2)verify
from .forms import OtpVerifyForm
def verify_otp(request):
    phone = request.session.get('user_phone_number')
    if not phone:
        return redirect('login-otp')

    if request.method == 'POST':
        form = OtpVerifyForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data['code']

            otp_obj = OtpCode.objects.filter(phone_number=phone,code=code).first()

            if otp_obj and not otp_obj.is_expired():
                if request.session.get('reset_password_mode'):
                    return redirect('set-new-password')
                else:
                    user = User.objects.get(phone_number=phone)
                    login(request, user)

                    otp_obj.delete()
                    del request.session['user_phone_number']

                    messages.success(request, 'خوش آمدید!')
                    return redirect('home')
            else:
                messages.error(request, 'کد نامعتبر یا منقضی شده است')
    else:
        form = OtpVerifyForm()

        return render(request, 'accounts/verify_otp.html', {'form': form})

#forget password
def forgot_password(request):
    if request.method == 'POST':
        form = OtpRequestForm(request.POST)
        if form.is_valid():
            phone_number = form.cleaned_data['phone_number']
            user = User.objects.filter(phone_number=phone_number).first()
            if user:
                OtpCode.objects.filter(phone_number=phone_number).delete()
                random_code = random.randint(100000, 999999)
                OtpCode.objects.create(phone_number=phone_number, code=random_code)
                send_otp_code(phone_number, random_code)

                request.session['user_phone_number'] = phone_number
                request.session['reset_password_mode'] = True
                messages.success(request, 'کد تایید برای بازیابی رمز عبور ارسال شد')
                return redirect('verify_otp')
            else:
                messages.error(request, 'کاربری با این شماره یافت نشد')

    else:
        form = OtpRequestForm()

    return render(request, 'accounts/forget_password.html', {'form': form})

from .forms import SetNewPasswordForm

def set_new_password(request):
    phone = request.session.get('user_phone_number')
    if not phone or not request.session.get('reset_password_mode'):
        return redirect('forgot_password')

    if request.method == 'POST':
        form = SetNewPasswordForm(request.POST)
        if form.is_valid():
            new_password = form.cleaned_data['password']
            user = User.objects.get(phone_number=phone)

            user.set_password(new_password)
            user.save()

            login(request, user)

            del request.session['user_phone_number']
            del request.session['reset_password_mode']

            messages.success(request, 'رمز عبور شما با موفقیت تغییر کرد.')
            return redirect('home')

    else:
        form = SetNewPasswordForm()

    return render(request, 'accounts/set_new_password.html', {'form': form})
