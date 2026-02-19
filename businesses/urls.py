from django.urls import path
from .views import *

urlpatterns = [
    path('create-business/', createBusiness, name='create-business'),
    path('business/<int:pk>/', BusinessDetailView.as_view(), name='business-detail'),
    path('business/<int:pk>/add-staff', addBusinessStaff, name='add-business-staff'),
    path('business/<int:pk>/add-image/', addBusinessImage, name='add-business-image'),
    path('staff/remove/<int:pk>/', removeStaff, name='remove-staff'),
    path('staff/update-role/<int:pk>/',updateStaffRoles, name='update-staff-roles'),
    path('image/delete/<int:pk>/',deleteBusinessImage, name='delete-business-image'),
    path('edit/<int:pk>/', editBusiness, name='edit-business'),
]
