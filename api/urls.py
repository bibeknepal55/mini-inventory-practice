from django.urls import path
from . import views


urlpatterns = [
    path(
        'products/',
        views.product_list,
        name='api_product_list'
    ),

    path(
        'products/<int:pk>/',
        views.product_detail,
        name='api_product_detail'
    ),
]