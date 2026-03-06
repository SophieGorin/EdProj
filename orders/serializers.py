from rest_framework import serializers
from .models import Order, OrderItem
from cart.models import Cart

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ('id', 'product', 'product_name', 'product_price', 'quantity')

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Order
        fields = ('id', 'user', 'first_name', 'last_name', 'email', 'phone',
                  'address', 'city', 'postal_code', 'status', 'total_amount',
                  'items', 'created_at')
        read_only_fields = ('user', 'status', 'total_amount')

class OrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ('first_name', 'last_name', 'email', 'phone',
                  'address', 'city', 'postal_code')
    
    def create(self, validated_data):
        user = self.context['request'].user
        cart = user.cart
        
        if not cart.items.exists():
            raise serializers.ValidationError("Корзина пуста")
        
        # Создание заказа
        order = Order.objects.create(
            user=user,
            total_amount=cart.get_total_price(),
            **validated_data
        )
        
        # Копирование элементов из корзины в заказ
        for cart_item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                product_name=cart_item.product.name,
                product_price=cart_item.product.price,
                quantity=cart_item.quantity
            )
            
            # Обновление количества товара на складе
            product = cart_item.product
            product.stock -= cart_item.quantity
            product.save()
        
        # Очистка корзины
        cart.items.all().delete()
        
        return order