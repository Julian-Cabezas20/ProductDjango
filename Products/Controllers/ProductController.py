from django.core.exceptions import ObjectDoesNotExist
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from Products.Services.ProductService import ProductService
from Products.Serializers.ProductDto import ProductDto


class ProductListCreateApi(APIView):

    def get(self, request):
        products = ProductService.listar_productos()
        serializer = ProductDto(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        product = ProductService.crear_producto(request.data)
        serializer = ProductDto(product)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ProductDetailApi(APIView):

    def get(self, request, product_id):
        try:
            product = ProductService.obtener_producto_por_id(product_id)
            serializer = ProductDto(product)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response(
                {'mensaje': 'Producto no encontrado.'},
                status=status.HTTP_404_NOT_FOUND
            )

    def put(self, request, product_id):
        try:
            product = ProductService.actualizar_producto(product_id, request.data)
            serializer = ProductDto(product)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response(
                {'mensaje': 'Producto no encontrado.'},
                status=status.HTTP_404_NOT_FOUND
            )

    def delete(self, request, product_id):
        try:
            ProductService.eliminar_producto(product_id)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ObjectDoesNotExist:
            return Response(
                {'mensaje': 'Producto no encontrado.'},
                status=status.HTTP_404_NOT_FOUND
            )