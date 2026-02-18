from django.contrib.auth.models import BaseUserManager


class UserManager(BaseUserManager):
    def create_user(self, phone_number, password=None, **extra_fields):
        if not phone_number:
            raise ValueError("وارد کردن شماره تماس الزامی است.")

        # شماره تماس را نرمالایز می‌کنیم
        user = self.model(phone_number=phone_number, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone_number, password=None, **extra_fields):
        # مقداردهی اولیه برای سطوح دسترسی ادمین
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        # استفاده از متد خود کلاس برای ساخت کاربر
        user = self.create_user(phone_number, password, **extra_fields)

        # تنظیم سطح دسترسی اختصاصی پلتفرم شما
        from .models import User  # ایمپورت داخلی برای جلوگیری از Circular Import
        user.access_level = User.AccessLevels.SUPER_ADMIN

        user.save(using=self._db)
        return user