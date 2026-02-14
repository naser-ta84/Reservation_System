from datetime import datetime, timedelta
from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError


class WorkShifts(models.Model):
    staff_member = models.ForeignKey(
        'businesses.BusinessStaff',
        on_delete=models.CASCADE,
        related_name='work_shifts',
    )
    date = models.DateField(verbose_name='تاریخ')
    start_time = models.TimeField(verbose_name='ساعت شروع')
    end_time = models.TimeField(verbose_name='ساعت پایان')
    slot_duration = models.PositiveIntegerField(
        default=30,
        help_text = 'مدت زمان هر نوبت به دقیقه'
    )
    class Meta:
        verbose_name = 'شیف کاری'
        verbose_name_plural = 'شیفت های کاری'

    def clean(self):
        if self.start_time >= self.end_time:
            raise ValidationError("ساعت پایان باید بعد از ساعت شروع باشد.")
        start_dt = datetime.combine(self.date, self.start_time)
        end_dt = datetime.combine(self.date, self.end_time)
        total_duration_minutes = (end_dt - start_dt).total_seconds() / 60

        if total_duration_minutes % self.slot_duration != 0:
            raise ValidationError(
                f"بازه زمانی انتخاب شده ({int(total_duration_minutes)} دقیقه) "
                f"بر مدت زمان هر نوبت ({self.slot_duration} دقیقه) بخش‌پذیر نیست. "
                f"لطفاً زمان شروع یا پایان را اصلاح کنید."
            )

    def __str__(self):
        return f"شیفت {self.staff_member} در {self.date}"

class TimeSlot(models.Model):
    staff_member = models.ForeignKey(
        'businesses.BusinessStaff',
        on_delete=models.CASCADE,
        related_name='available_slots',
    )
    date = models.DateField(verbose_name='تاریخ')
    start_time = models.TimeField(verbose_name='ساعت شروع')
    end_time = models.TimeField(verbose_name='ساعت پایان')
    is_reserved = models.BooleanField(default=False, verbose_name='رزرو شده؟')

    class Meta:
        verbose_name = 'بازه زمانی'
        verbose_name_plural = 'بازه های زمانی'
        unique_together = ('staff_member', 'date', 'start_time')

    def clean(self):
        if self.start_time >= self.end_time:
            raise ValidationError("ساعت پایان باید بعد از ساعت شروع باشد.")

    @property
    def duration_minutes(self):
        start = datetime.combine(self.date, self.start_time)
        end = datetime.combine(self.date, self.end_time)
        return (end - start).total_seconds()/60

    def can_accommodate(self, service):
        service_minutes = service.duration.total_seconds() / 60
        return self.duration_minutes >= service_minutes and not self.is_reserved

    def __str__(self):
        return f'{self.staff_member.user.get_full_name()} {self.date} ({self.start_time})'


class Appointment(models.Model):
    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='my_appointments',
    )
    service = models.ForeignKey(
        'services.Service',
        on_delete=models.CASCADE,
        related_name='appointments',
    )
    slot = models.OneToOneField(
        TimeSlot,
        on_delete=models.PROTECT,
        related_name='appointment',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    total_price = models.DecimalField(max_digits=12, decimal_places=0)

    class StatusChoices(models.TextChoices):
        pending = 'در حال انتظار تایید'
        confirmed = 'تایید شده'
        cancelled = 'لغو شده'
        completed = 'انجام شده'

    status = models.CharField(
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.pending,
    )

    class Meta:
        verbose_name = 'نوبت رزرو شده'
        verbose_name_plural = 'نوبت‌های رزرو شده'
