import grpc

from Products.Models.Product import Product
from GrpcApp.Generated import product_pb2
from GrpcApp.Generated import product_pb2_grpc


class ProductGrpcService(product_pb2_grpc.ProductServiceServicer):

    def CreateProduct(self, request, context):
        if not request.nombre.strip():
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, "El nombre es obligatorio.")

        if request.precio <= 0:
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, "El precio debe ser mayor a cero.")

        product = Product.objects.create(
            nombre=request.nombre,
            descripcion=request.descripcion,
            precio=request.precio
        )

        return self.map_product_to_response(product)

    def GetProduct(self, request, context):
        try:
            product = Product.objects.get(id=request.id)
            return self.map_product_to_response(product)
        except Product.DoesNotExist:
            context.abort(grpc.StatusCode.NOT_FOUND, "Producto no encontrado.")

    def ListProducts(self, request, context):
        products = Product.objects.all().order_by("id")

        response = product_pb2.ProductListResponse()

        for product in products:
            response.products.append(self.map_product_to_response(product))

        return response

    def UpdateProduct(self, request, context):
        if not request.nombre.strip():
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, "El nombre es obligatorio.")

        if request.precio <= 0:
            context.abort(grpc.StatusCode.INVALID_ARGUMENT, "El precio debe ser mayor a cero.")

        try:
            product = Product.objects.get(id=request.id)
            product.nombre = request.nombre
            product.descripcion = request.descripcion
            product.precio = request.precio
            product.save()

            return self.map_product_to_response(product)
        except Product.DoesNotExist:
            context.abort(grpc.StatusCode.NOT_FOUND, "Producto no encontrado.")

    def DeleteProduct(self, request, context):
        try:
            product = Product.objects.get(id=request.id)
            product.delete()

            return product_pb2.DeleteProductResponse(
                ok=True,
                message="Producto eliminado correctamente."
            )
        except Product.DoesNotExist:
            context.abort(grpc.StatusCode.NOT_FOUND, "Producto no encontrado.")

    def map_product_to_response(self, product):
        return product_pb2.ProductResponse(
            id=product.id,
            nombre=product.nombre,
            descripcion=product.descripcion,
            precio=float(product.precio)
        )