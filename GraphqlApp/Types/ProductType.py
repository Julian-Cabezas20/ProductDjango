from graphene_django import DjangoObjectType
from Products.Models.Product import Product


class ProductType(DjangoObjectType):
    class Meta:
        model = Product
        fields = ("id", "nombre", "descripcion", "precio")