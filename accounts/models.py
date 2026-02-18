from django.db import models


#User model
from django.contrib.auth.models import AbstractUser ,PermissionsMixin
from .managers import UserManager

class User(AbstractUser,PermissionsMixin):
    username = None
    phone_number = models.CharField(max_length=11,unique=True,verbose_name='شماره تماس')
    first_name = models.CharField(max_length=50,verbose_name='نام')
    last_name = models.CharField(max_length=50,verbose_name='نام خانوادگی')

    class AccessLevels(models.IntegerChoices):
        CUSTOMER = 1,
        STAFF = 2,
        OWNER = 3,
        SUPER_ADMIN = 4,

    access_level =models.IntegerField(
        choices=AccessLevels.choices,
        default=AccessLevels.CUSTOMER,
        verbose_name='سطح دسترسی'
    )
    @property
    def is_at_least_owner(self):
        return self.access_level>=self.AccessLevels.OWNER

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = ['first_name','last_name']

    def __str__(self):
        return f'{self.first_name} {self.last_name} : {self.phone_number}'

    class Meta:
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربران'

#Otp model
from django.utils import timezone
import datetime

class OtpCode(models.Model):
    phone_number = models.CharField(max_length=11,verbose_name='شماره تماس')
    code = models.PositiveIntegerField()
    created = models.DateTimeField(auto_now_add=True)

    def is_expired(self):
        now = timezone.now()
        diff = now - self.created
        return diff.total_seconds() > 120

    def __str__(self):
        return f'{self.phone_number} : {self.code} : {self.created}'