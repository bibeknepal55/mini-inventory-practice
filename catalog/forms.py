from django import forms
from .models import Product


class ProductForm(forms.ModelForm):

    class Meta:
        model = Product

        fields = [
            'name',
            'description',
            'price',
            'quantity',
            'category',
            'suppliers',
        ]

    def clean_name(self):
        name = self.cleaned_data['name']

        name = name.strip()

        if not name:
            raise forms.ValidationError(
                "Product name cannot be empty."
            )

        return name

    def clean_price(self):
        price = self.cleaned_data['price']

        if price <= 0:
            raise forms.ValidationError(
                "Price must be greater than zero."
            )

        return price