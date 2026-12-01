from django.urls import path
from . import views
urlpatterns = [
    path('', views.dex),
    path('calculate', views.calculate, name='calculate'),
    path('create_product', views.CreateProduct, name='create_product'),
    path('get_product', views.get_product, name='get_product'),
    path('get_all_products', views.get_all_products, name='get_all_products'),
    path('delete_product', views.delete_product, name='delete_product'),
    path('update_product', views.update_product, name='update_product'),
]