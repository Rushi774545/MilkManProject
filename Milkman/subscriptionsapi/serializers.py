from rest_framework import serializers
from milkapp.models import Subscription


class SubscriptionSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source='customer.name', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    milkman_name = serializers.CharField(source='milkman.name', read_only=True)
    
    class Meta:
        model = Subscription
        fields = [
            'id', 'customer', 'customer_name', 'product', 'product_name',
            'milkman', 'milkman_name', 'frequency', 'quantity', 'custom_days',
            'price_per_unit', 'status', 'start_date', 'end_date',
            'total_amount', 'amount_paid', 'created_at'
        ]
        read_only_fields = ['id', 'customer', 'milkman', 'price_per_unit', 'total_amount', 'created_at']


class SubscriptionCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subscription
        fields = [
            'product', 'frequency', 'quantity', 'custom_days',
            'start_date', 'end_date'
        ]
    
    def create(self, validated_data):
        validated_data['customer'] = self.context['request'].user.customer_profile
        product = validated_data['product']
        validated_data['milkman'] = product.milkman
        validated_data['price_per_unit'] = product.price
        
        subscription = Subscription.objects.create(**validated_data)
        subscription.calculate_total_amount()
        subscription.save()
        
        return subscription


class SubscriptionListSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source='customer.name', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    milkman_name = serializers.CharField(source='milkman.name', read_only=True)
    
    class Meta:
        model = Subscription
        fields = [
            'id', 'customer_name', 'product_name', 'milkman_name',
            'frequency', 'status', 'start_date', 'total_amount'
        ]
