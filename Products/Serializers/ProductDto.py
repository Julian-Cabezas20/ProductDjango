from rest_framework import serializers
from Products.Models.Product import Product


class ProductDto(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'nombre', 'descripcion', 'precio']

    def validate_nombre(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError('El nombre del producto es obligatorio.')
        return value

    def validate_precio(self, value):
        if value <= 0:
            raise serializers.ValidationError('El precio debe ser mayor a cero.')
        return value