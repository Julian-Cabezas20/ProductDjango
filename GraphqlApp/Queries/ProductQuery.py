import graphene

from Products.Models.Product import Product
from GraphqlApp.Types.ProductType import ProductType


class ProductQuery(graphene.ObjectType):
    all_products = graphene.List(ProductType)
    product_by_id = graphene.Field(ProductType, id=graphene.Int(required=True))

    def resolve_all_products(self, info):
        return Product.objects.all().order_by("id")

    def resolve_product_by_id(self, info, id):
        try:
            return Product.objects.get(id=id)
        except Product.DoesNotExist:
            return None