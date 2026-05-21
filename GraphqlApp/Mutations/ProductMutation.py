import graphene
from decimal import Decimal

from Products.Models.Product import Product
from GraphqlApp.Types.ProductType import ProductType


class CreateProduct(graphene.Mutation):
    class Arguments:
        nombre = graphene.String(required=True)
        descripcion = graphene.String(required=True)
        precio = graphene.String(required=True)

    product = graphene.Field(ProductType)

    def mutate(self, info, nombre, descripcion, precio):
        product = Product.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            precio=Decimal(precio)
        )
        return CreateProduct(product=product)


class UpdateProduct(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)
        nombre = graphene.String(required=True)
        descripcion = graphene.String(required=True)
        precio = graphene.String(required=True)

    product = graphene.Field(ProductType)

    def mutate(self, info, id, nombre, descripcion, precio):
        product = Product.objects.get(id=id)
        product.nombre = nombre
        product.descripcion = descripcion
        product.precio = Decimal(precio)
        product.save()
        return UpdateProduct(product=product)


class DeleteProduct(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)

    ok = graphene.Boolean()

    def mutate(self, info, id):
        product = Product.objects.get(id=id)
        product.delete()
        return DeleteProduct(ok=True)


class ProductMutation(graphene.ObjectType):
    create_product = CreateProduct.Field()
    update_product = UpdateProduct.Field()
    delete_product = DeleteProduct.Field()