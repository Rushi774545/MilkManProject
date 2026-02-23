from rest_framework import serializers
from milkapp.models import Order


class OrderSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source='customer.name', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    milkman_name = serializers.CharField(source='milkman.name', read_only=True)
    subscription_id = serializers.IntegerField(source='subscription.id', read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'subscription_id', 'customer', 'customer_name',
            'product', 'product_name', 'milkman', 'milkman_name',
            'quantity', 'price', 'total_price', 'delivery_date',
            'status', 'delivery_notes', 'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'customer', 'milkman', 'price', 'created_at', 'updated_at'
        ]


class OrderListSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source='customer.name', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    milkman_name = serializers.CharField(source='milkman.name', read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'customer_name', 'product_name', 'milkman_name',
            'quantity', 'total_price', 'delivery_date', 'status'
        ]


class OrderStatusUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['status', 'delivery_notes']
