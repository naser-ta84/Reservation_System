from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import DetailView

from .forms import CreateBusinessForm ,AddBusinessStaffForm,AddBusinessImageForm
from .models import Business ,BusinessStaff
from accounts.models import User

@login_required
def createBusiness(request):
    user = request.user

    if not user.is_at_least_owner:
        messages.error(request, 'شما دسترسی ثبت کسب و کار را ندارید.')
        return redirect('profile')

    if request.method == 'POST':
        form = CreateBusinessForm(request.POST,request.FILES)

        if form.is_valid():
            business = form.save(commit=False)
            business.owner = user
            business.save()
            messages.success(request, 'کسب و و کار با موفقیت ثبت گردید.')
            return redirect('profile')
    else:
        form = CreateBusinessForm()

    return render(request, 'businesses/create.html', {'form': form})

class BusinessDetailView(DetailView):
    model = Business
    context_object_name = 'business'
    template_name = 'businesses/detail.html'

@login_required
def addBusinessStaff(request, pk):
    user = request.user
    business = get_object_or_404(Business, pk=pk, owner=user)
    if request.method == 'POST':
        form = AddBusinessStaffForm(request.POST)
        if form.is_valid():
            phone_number = form.cleaned_data['phone']
            staff_user = User.objects.filter(phone_number=phone_number).first()

            if staff_user:
                if BusinessStaff.objects.filter(user=staff_user, business=business):
                    messages.error(request,'این کاربر در حال حاضر عضو پرسنل این مرکز است.')
                else:
                    business_staff = form.save(commit=False)
                    business_staff.user = staff_user
                    business_staff.business = business
                    business_staff.save()
                    messages.success(request, f'کاربر {phone_number} با موفقیت اضافه شد.')
                    return redirect('business-detail', pk=pk)
            else:
                messages.error(request, f'کاربری با شماره {phone_number} در سیستم یافت نشد.')

        return redirect('business-detail', pk=pk)
    else:
        form = AddBusinessStaffForm()

    return render(request, 'businesses/add-business-staff.html', {'form': form,'business': business})
@login_required
def addBusinessImage(request, pk):
    user = request.user
    business = get_object_or_404(Business, pk=pk, owner=user)
    if request.method == 'POST':
        form = AddBusinessImageForm(request.POST,request.FILES)
        if form.is_valid():
            business_image = form.save(commit=False)
            business_image.business = business
            business_image.save()
            messages.success(request, 'تصویر با موفقیت به گالری اضافه شد.')
            return redirect('business-detail', pk=pk)
        else:
            messages.error(request, 'خطایی در آپلود تصویر رخ داد.')
    else:
        form = AddBusinessImageForm()

    return render(request, 'businesses/add-business-image.html', {'form': form, 'business': business})

