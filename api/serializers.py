from rest_framework import serializers
from catalog.models import Product


class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = '__all__'

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Price must be greater than zero."
            )

        return value

        fields = [
            'id',
            'name',
            'description',
            'price',
            'quantity',
            'category',
            'suppliers',
            'created_at',
        ]

        read_only_fields = ['id', 'created_at']