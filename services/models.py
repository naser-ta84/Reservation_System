from django.db import models
from businesses.models import Business,BusinessStaff


class ServiceCategory(models.Model):
    business = models.ForeignKey(
        Business,
        on_delete=models.CASCADE,
        related_name='service_categories',
    )
    title = models.CharField(max_length=120,verbose_name='عنوان دسته بندی')

    class Meta:
        verbose_name = 'دسته بندی خدمات'
        verbose_name_plural = 'دسته بندی‌های خدمات'

    def __str__(self):
        return f"{self.title} ({self.business.title})"

class Service(models.Model):
    business = models.ForeignKey(
        Business,
        on_delete=models.CASCADE,
        related_name='services',
        verbose_name='کسب و کار'
    )
    category = models.ForeignKey(
        ServiceCategory,
        on_delete=models.SET_NULL,
        null=True,
        related_name='services',
        verbose_name='دسته بندی'
    )
    specialists = models.ManyToManyField(
        BusinessStaff,
        related_name='services',
        verbose_name='متخصصین این خدمت'
    )

    title = models.CharField(max_length=200,verbose_name='نام خدمت')
    price = models.DecimalField(max_digits=12,decimal_places=0,verbose_name='قیمت(تومان)')
    duration = models.DurationField(verbose_name='مدت زمان')
    description = models.TextField(blank=True,null=True,verbose_name='توضیحات خدمت')
    is_active = models.BooleanField(default=True,verbose_name='وضعیت ارائه')

    class Meta:
        verbose_name = 'خدمت'
        verbose_name_plural = 'خدمات'

    def __str__(self):
        return f"{self.title} - {self.business.title}"