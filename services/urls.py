from django.urls import path
from .views import *

urlpatterns = [
    path('business/<int:business_pk>/', add_service, name='add_service'),
    path('business/<int:business_pk>/', add_service_category, name='add_service_category'),
]