from rest_framework import serializers
from milkapp.models import Product, Category, Milkman


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'icon']


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    milkman_name = serializers.CharField(source='milkman.name', read_only=True)
    
    class Meta:
        model = Product
        fields = [
            'id', 'name', 'description', 'category', 'category_name',
            'quantity', 'unit', 'price', 'is_available', 'milkman',
            'milkman_name', 'availability_days', 'delivery_time',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'milkman']
    
    def create(self, validated_data):
        validated_data['milkman'] = self.context['request'].user.milkman
        return super().create(validated_data)


class ProductListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    milkman_name = serializers.CharField(source='milkman.name', read_only=True)
    
    class Meta:
        model = Product
        fields = [
            'id', 'name', 'category_name', 'quantity', 'unit',
            'price', 'is_available', 'milkman_name', 'delivery_time'
        ]
