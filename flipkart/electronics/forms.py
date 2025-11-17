from django import forms
from .models import product


class Product_form(forms.ModelForm):
    class Meta:
        model = product
        fields =['id','name','price','description']
        