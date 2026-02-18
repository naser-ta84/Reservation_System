from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError

class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name='کاربر مربوطه'
    )
    bio = models.TextField(blank=True,null=True,verbose_name='درباره من')

    def validate_image(image):
        file_size = image.size
        limit_mb = 2
        if file_size > limit_mb * 1024 * 1024:
            raise ValidationError(f"حجم عکس نباید بیشتر از {limit_mb} مگابایت باشد.")

    image = models.ImageField(upload_to='profiles/',validators=[validate_image],blank=True,null=True,verbose_name='عکس پروفایل')
    specialty = models.CharField(max_length=100, blank=True, null=True, verbose_name='تخصص')

    @property
    def full_name(self):
        return self.user.first_name + ' ' + self.user.last_name

    @property
    def get_avatar(self):
        if self.image and hasattr(self.image, 'url'):
            return self.image.url
        return '/static/images/default-avatar.png'

    def __str__(self):
        return f'پروفایل {self.full_name} : {self.user.phone_number}'