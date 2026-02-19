from django.shortcuts import render ,redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from businesses.models import Business,BusinessStaff
from .forms import *

@login_required
def user_profile(request):
    user = request.user
    profile = user.profile
    owned_businesses = None
    staff_workplaces = None

    if user.access_level != User.AccessLevels.CUSTOMER:
        if user.is_at_least_owner:
            owned_businesses = Business.objects.filter(owner=user)

        staff_workplaces = BusinessStaff.objects.filter(user=user).select_related('business')



    context = {
        'profile': profile,
        'owned_businesses': owned_businesses,
        'staff_workplaces': staff_workplaces,
    }

    return render(request, 'profiles/profile.html',context)

@login_required
def edit_profile(request):
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'پروفایل شما با موفقیت آپدیت شد!')
            return redirect('profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }
    return render(request, 'profiles/edit_profile.html', context)

from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm

@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'رمز عبور شما با موفقیت تغییر کرد!')
            return redirect('profile')
        else:
            messages.error(request, 'لطفاً خطاهای زیر را اصلاح کنید.')
    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'profiles/change_password.html', {'form': form})