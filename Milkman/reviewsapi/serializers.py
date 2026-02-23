from rest_framework import serializers
from milkapp.models import Review


class ReviewSerializer(serializers.ModelSerializer):
    """Full Review details"""
    customer_name = serializers.CharField(source='customer.user.get_full_name', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    
    class Meta:
        model = Review
        fields = ['id', 'customer', 'customer_name', 'product', 'product_name', 
                  'rating', 'review_text', 'created_at']
        read_only_fields = ['id', 'created_at', 'customer_name', 'product_name']


class ReviewListSerializer(serializers.ModelSerializer):
    """Simplified Review list"""
    customer_name = serializers.CharField(source='customer.user.get_full_name', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    
    class Meta:
        model = Review
        fields = ['id', 'customer_name', 'product_name', 'rating', 'review_text']
        read_only_fields = fields


class ReviewCreateSerializer(serializers.ModelSerializer):
    """Create/Update Review"""
    
    class Meta:
        model = Review
        fields = ['product', 'rating', 'review_text']
