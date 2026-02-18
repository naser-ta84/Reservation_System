from django.urls import path
from .views import *

urlpatterns = [
    path('create-business/', createBusiness, name='create-business'),
    path('business/<int:pk>/',BusinessDetailView.as_view(), name='business-detail'),
    path('business/<int:pk>/add-staff', addBusinessStaff, name='add-business-staff'),
    path('business/<int:pk>/add-image/', addBusinessImage, name='add-business-image'),
]