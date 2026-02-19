from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import *
from businesses.models import Business,BusinessStaff
from django.core.exceptions import PermissionDenied


@login_required
def add_service(request,business_pk):
    business = get_object_or_404(Business, pk=business_pk)

    is_owner = business.owner == request.user
    is_staff_admin = request.user.workplaces.filter(
        business = business,
        role_type =  BusinessStaff.BusinessRoles.ADMIN
    ).exists()

    if not(is_owner or is_staff_admin):
        raise PermissionDenied("شما سطح دسترسی لازم برای مدیریت خدمات را ندارید.")

    if request.method == 'POST':
        form = ServiceForm(request.POST, business=business)
        if form.is_valid():
            service = form.save(commit=False)
            service.business = business
            service.save()
            form.save_m2m()
            return redirect('business_detail', pk=business.pk)
    else:
        form = ServiceForm(business=business)

    return render(request,'services/add_service.html',{'form':form,'business':business})

@login_required
def add_service_category(request,business_pk):
    business = get_object_or_404(Business, pk=business_pk)

    is_owner = business.owner == request.user
    is_staff_admin = request.user.workplaces.filter(
        business = business,
        role_type = BusinessStaff.BusinessRoles.ADMIN
    )
    if not(is_owner or is_staff_admin):
        raise PermissionDenied("شما سطح دسترسی لازم برای مدیریت خدمات را ندارید.")

    if request.method == 'POST':
        form = ServiceCategoryForm(request)
        if form.is_valid():
            category = form.save(commit=False)
            category.business = business
            category.save()
            return redirect('business_detail', pk=business.pk)
    else:
        form = ServiceCategoryForm()

    return render(request,'services/add_category.html',{'form':form,'business':business})
