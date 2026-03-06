from django.urls import path
from .views import CartView, AddToCartView, UpdateCartItemView, RemoveFromCartView

urlpatterns = [
    path('', CartView.as_view(), name='cart-detail'),
    path('add/<int:product_id>/', AddToCartView.as_view(), name='cart-add'),
    path('item/<int:item_id>/', UpdateCartItemView.as_view(), name='cart-item-update'),
    path('item/<int:item_id>/remove/', RemoveFromCartView.as_view(), name='cart-item-remove'),
]