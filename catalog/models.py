from django.db import models

# Create your models here.

class Category(models.Model):

    name = models.CharField(max_length=100, unique=True)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Supplier(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name

class Product(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    quantity = models.PositiveIntegerField(default=0)

    category = models.ForeignKey(
    Category,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="products"
    )

    suppliers = models.ManyToManyField(
    Supplier,
    related_name="products",
    blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class ProductDetails(models.Model):

    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name="details"
    )

    warranty_months = models.PositiveIntegerField(default=0)

    specifications = models.TextField(blank=True)

    def __str__(self):
        return f"Details for {self.product.name}"

