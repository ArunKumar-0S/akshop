from django import forms
from myapp.models import *

class customer_form(forms.ModelForm):
    class Meta:
        model=customer_register_model
        fields='__all__'

class product_form(forms.ModelForm):
    class Meta:
        model=product_model
        fields='__all__'
 

