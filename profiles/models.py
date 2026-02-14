from django.db import models
from django.conf import settings

class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name='کاربر مربوطه'
    )
    bio = models.TextField(blank=True,null=True,verbose_name='درباره من')
    image = models.ImageField(upload_to='profiles/',blank=True,null=True,verbose_name='عکس پروفایل')
    specialty = models.CharField(max_length=100, blank=True, null=True, verbose_name='تخصص')

    @property
    def full_name(self):
        return self.user.first_name + ' ' + self.user.last_name
    def __str__(self):
        return f'پروفایل {self.full_name} : {self.user.phone_number}'