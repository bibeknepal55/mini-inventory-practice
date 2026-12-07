from django.contrib import admin

from .models import (
    Category,
    Product,
    ProductDetails,
    Supplier
)

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(ProductDetails)
admin.site.register(Supplier)