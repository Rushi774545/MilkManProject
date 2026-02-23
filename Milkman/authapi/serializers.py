from rest_framework import serializers
from django.contrib.auth.models import User
from milkapp.models import Milkman, Customer


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class MilkmanSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Milkman
        fields = ['id', 'user', 'name', 'phone', 'email', 'address', 'city', 'state', 'pincode', 'rating', 'is_verified', 'total_customers']
        read_only_fields = ['id', 'rating', 'is_verified', 'total_customers', 'created_at', 'updated_at']


class CustomerSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Customer
        fields = ['id', 'user', 'name', 'phone', 'email', 'address', 'city', 'state', 'pincode', 'rating']
        read_only_fields = ['id', 'rating', 'created_at', 'updated_at']


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True, min_length=8)
    role = serializers.ChoiceField(choices=['milkman', 'customer'])
    name = serializers.CharField(max_length=100)
    phone = serializers.CharField(max_length=20)
    address = serializers.CharField()
    city = serializers.CharField(max_length=100)
    state = serializers.CharField(max_length=100)
    pincode = serializers.CharField(max_length=10)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password_confirm', 'role', 'name', 'phone', 'address', 'city', 'state', 'pincode']
    
    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError("Passwords do not match!")
        return data
    
    def create(self, validated_data):
        role = validated_data.pop('role')
        name = validated_data.pop('name')
        phone = validated_data.pop('phone')
        address = validated_data.pop('address')
        city = validated_data.pop('city')
        state = validated_data.pop('state')
        pincode = validated_data.pop('pincode')
        password = validated_data.pop('password')
        validated_data.pop('password_confirm')
        
        user = User.objects.create_user(**validated_data, password=password)
        
        if role == 'milkman':
            Milkman.objects.create(
                user=user,
                name=name,
                phone=phone,
                email=user.email,
                address=address,
                city=city,
                state=state,
                pincode=pincode
            )
        else:
            Customer.objects.create(
                user=user,
                name=name,
                phone=phone,
                email=user.email,
                address=address,
                city=city,
                state=state,
                pincode=pincode
            )
        
        return user
