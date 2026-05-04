from django.urls import path
from Products.Controllers.ProductController import ProductListCreateApi, ProductDetailApi


urlpatterns = [
    path('products/', ProductListCreateApi.as_view(), name='products-list-create'),
    path('products/<int:product_id>/', ProductDetailApi.as_view(), name='products-detail'),
]