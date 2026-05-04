from Products.Models.Product import Product
from Products.Serializers.ProductDto import ProductDto


class ProductService:

    @staticmethod
    def listar_productos():
        return Product.objects.all().order_by('id')

    @staticmethod
    def obtener_producto_por_id(product_id):
        return Product.objects.get(id=product_id)

    @staticmethod
    def crear_producto(data):
        serializer = ProductDto(data=data)
        serializer.is_valid(raise_exception=True)
        return serializer.save()

    @staticmethod
    def actualizar_producto(product_id, data):
        product = Product.objects.get(id=product_id)
        serializer = ProductDto(product, data=data)
        serializer.is_valid(raise_exception=True)
        return serializer.save()

    @staticmethod
    def eliminar_producto(product_id):
        product = Product.objects.get(id=product_id)
        product.delete()