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

#otp-code login form
class OtpRequestForm(forms.Form):
    phone_number = forms.CharField(
        max_length=11,
        widget=forms.TextInput(
            attrs={
                'placeholder':'شماره موبایل',
                'class': 'auth-input',
            }
        ),
        label='شماره موبایل'
    )

class OtpVerifyForm(forms.Form):
    code = forms.IntegerField(
        widget=forms.NumberInput(
            attrs={
                'placeholder':'کد ۵ رقمی',
                'class': 'auth-input',
            }
        ),
        label='کد تایید'
    )

#reset password
class SetNewPasswordForm(forms.Form):
    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder':'رمز عبور جدید',
                'class': 'auth-input',
            }
        )
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder':'تکرار رمز عبور'
            }
        ),
        label='تکرار رمز عبور'
    )

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password != confirm_password:
            raise forms.ValidationError("رمز عبور و تکرار آن مطابقت ندارند")
