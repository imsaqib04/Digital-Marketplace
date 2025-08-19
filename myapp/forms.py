# mysite/myapp/forms.py

from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'file']

##      addtional i add this 
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter product name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Describe your product'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 99.99'}),
            'file': forms.FileInput(attrs={'class': 'form-control-file'}),
        }
        labels = {
            'name': 'Product Name',
            'file': 'Product File (e.g., .zip, .pdf)',
        }
        help_texts = {
            'price': 'Set the price in INR.',
        }