from django import forms
from django.contrib.auth import get_user_model
from.models import Profile
User = get_user_model()


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'w-full p-3 bg-gray-50 border rounded-xl'}),
            'last_name': forms.TextInput(attrs={'class': 'w-full p-3 bg-gray-50 border rounded-xl'}),
        }

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['image', 'specialty','bio']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 3, 'class': 'w-full p-3 bg-gray-50 border rounded-xl'}),
            'specialty': forms.TextInput(attrs={'class': 'w-full p-3 bg-gray-50 border rounded-xl'}),
        }
