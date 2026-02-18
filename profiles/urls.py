from django.urls import path
from .views import *

urlpatterns = [
    path('profile/',user_profile, name='profile'),
    path('edit_profile/',edit_profile,name='edit_profile'),
    path('change_password/',change_password,name='change_password'),
]