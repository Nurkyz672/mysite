from django.urls import path
from .views import category_list, product_list, product_create_view, ProductDetailView,ProductUpdateView,ProductDeleteView


urlpatterns = [
    path('', product_list, name='home'),
    path('category/', category_list, name='category_list'),
    path('products/', product_list, name='product_list'),
    path('create/', product_create_view, name='product_create'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('update/<int:pk>/', ProductUpdateView.as_view(), name='product_update'),
    path('delete/<int:pk>/',ProductDeleteView.as_view(), name='product_delete')
]
