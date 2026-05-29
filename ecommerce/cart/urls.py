from django.urls import path
from rest_framework.routers import DefaultRouter
from django.contrib import admin
from django.urls import path, include

from .views import (
    add_to_cart,
    view_cart,
    update_cart,
    remove_from_cart,
    product_list,
    ProductViewSet,
    OrderViewSet
)

router = DefaultRouter()

router.register(
    r'products',
    ProductViewSet,
    basename='products'
)

router.register(
    r'orders',
    OrderViewSet,
    basename='orders'
)

urlpatterns = [
    path('', product_list, name='product_list'),
    path('cart/', view_cart, name='view_cart'),
    path('add/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('update/<int:item_id>/', update_cart, name='update_cart'),
    path('remove/<int:item_id>/', remove_from_cart, name='remove_from_cart'),
     path('admin/', admin.site.urls),

    path('', include('cart.urls')),
    path('api/', include('cart.urls')),
]
]

urlpatterns += router.urls
