from django import forms
from services.models import *

class ServiceCategoryForm(forms.ModelForm):
    class Meta:
        model = ServiceCategory
        fields = ['title']

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['category','specialists','title','price','duration','description','is_active']

    def __init__(self, *args, **kwargs):
        business = kwargs.pop('business', None)
        super(ServiceForm, self).__init__(*args, **kwargs)

        if business:
            self.fields['category'].queryset = ServiceCategory.objects.filter(business=business)
            self.fields['specialists'].queryset = BusinessStaff.objects.filter(business=business)

