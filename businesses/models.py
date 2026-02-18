from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError

class Business(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='owned_businesses',
        verbose_name='مالک امتیاز',
        blank=True,
        null=True
    )

    title = models.CharField(max_length=200, verbose_name='نام تجاری')
    category = models.CharField(max_length=200, verbose_name='دسته بندی شغلی')

    address = models.TextField(verbose_name='ادرس دقیق کسب و کار')
    phone = models.CharField(max_length=15,verbose_name='شماره تماس مرکز')

    description =  models.TextField(blank=True,verbose_name='توضیحات و معرفی')
    logo = models.ImageField(upload_to='business_logos/',blank=True,null=True,verbose_name='لوگو')

    is_active = models.BooleanField(default=True,verbose_name='وضعیت فعالیت')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'کسب‌وکار'
        verbose_name_plural = 'کسب‌وکارها'

    def clean(self):
        if self.owner:
            if self.owner.access_level < 3:
                 raise ValidationError("کاربر انتخاب شده سطح دسترسی لازم برای مالکیت کسب‌وکار را ندارد.")

    def __str__(self):
        return self.title

class BusinessStaff(models.Model):
    user =  models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='workplaces',
        verbose_name='کاربر(پرسنل)'
    )

    business = models.ForeignKey(
        Business,
        on_delete=models.CASCADE,
        related_name='staff_members',
        verbose_name='محل کار'
    )

    class BusinessRoles(models.TextChoices):
        ADMIN = 'admin',
        STAFF = 'staff',
    role_type = models.CharField(
        max_length=10,
        choices=BusinessRoles.choices,
        default=BusinessRoles.ADMIN,
        verbose_name='نقش در کسب و کار'
    )
    role_title = models.CharField(max_length=100,verbose_name='سمت در این مرکز')
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('user', 'business')
        verbose_name = 'رابطه پرسنلی'
        verbose_name_plural = 'مدیریت پرسنل'

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.role_type} در {self.business.title}"

class BusinessImage(models.Model):
    business = models.ForeignKey(
        Business,
        on_delete=models.CASCADE,
        related_name='images',
        verbose_name='کسب و کار مربوطه'
    )
    image = models.ImageField(upload_to='business_gallery/',verbose_name='تصویر')
    alt_text = models.CharField(max_length=200,blank=True,verbose_name='متن جایگزین',default='عکس موجود نیست')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'تصویر گالری'
        verbose_name_plural = 'گالری تصاویر'

    def __str__(self):
        return f'عکس برای {self.business.title}'