from django.urls import path
from .views import *

urlpatterns = [
    path('register/', user_register, name='register'),
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),
    path('login-otp/',user_login_otp,name='login-otp'),
    path('verify_otp/',verify_otp,name='verify_otp'),
    path('forgot-password/', forgot_password, name='forgot_password'),
    path('set-new-password/',set_new_password,name='set-new-password'),
]