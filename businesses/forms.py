from django import forms
from businesses.models import Business, BusinessStaff, BusinessImage

class CreateBusinessForm(forms.ModelForm):
    class Meta:
        model = Business
        fields = ['title', 'category', 'address','phone','description','logo']
        widgets = {
            'description': forms.Textarea(
                attrs={
                    'rows': 4
                }
            ),
        }

class AddBusinessStaffForm(forms.ModelForm):
    phone = forms.CharField(max_length=11,label='شماره تماس پرسنل')
    class Meta:
        model = BusinessStaff
        fields = ['role_type','role_title']

class AddBusinessImageForm(forms.ModelForm):
    class Meta:
        model = BusinessImage
        fields = ['image']

