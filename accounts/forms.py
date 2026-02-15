from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model

User = get_user_model()

#register
class UserRegisterForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('phone_number','first_name','last_name')
        exclude = ('username',)

#login
class UserLoginForm(AuthenticationForm):
     username = forms.CharField(
         widget=forms.TextInput(
             attrs={
                 'class': 'auth-input',
                 'placeholder': 'شماره موبایل',
             }
         ),
         label='شماره موبایل'
     )
