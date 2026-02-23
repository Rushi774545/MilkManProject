from rest_framework import viewsets, status, views
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from milkapp.models import Milkman, Customer
from .serializers import (
    UserSerializer, MilkmanSerializer, CustomerSerializer, UserRegistrationSerializer
)


class RegisterViewSet(viewsets.ViewSet):
    """User Registration API"""
    permission_classes = [AllowAny]
    
    def create(self, request):
        """Register new user (Milkman or Customer)"""
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                'message': 'User registered successfully',
                'user_id': user.id,
                'username': user.username,
                'email': user.email
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginViewSet(viewsets.ViewSet):
    """User Login API"""
    permission_classes = [AllowAny]
    
    def create(self, request):
        """Login user and return session info"""
        username = request.data.get('username')
        password = request.data.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            
            # Determine user type
            user_type = None
            if hasattr(user, 'milkman'):
                user_type = 'milkman'
            elif hasattr(user, 'customer_profile'):
                user_type = 'customer'
            
            return Response({
                'message': 'Login successful',
                'user_id': user.id,
                'username': user.username,
                'email': user.email,
                'user_type': user_type
            }, status=status.HTTP_200_OK)
        
        return Response({
            'error': 'Invalid credentials'
        }, status=status.HTTP_401_UNAUTHORIZED)


class LogoutViewSet(viewsets.ViewSet):
    """User Logout API"""
    permission_classes = [IsAuthenticated]
    
    def create(self, request):
        """Logout user"""
        logout(request)
        return Response({
            'message': 'Logout successful'
        }, status=status.HTTP_200_OK)


class UserProfileViewSet(viewsets.ViewSet):
    """User Profile API"""
    permission_classes = [IsAuthenticated]
    
    def list(self, request):
        """Get current user profile"""
        user = request.user
        serializer = UserSerializer(user)
        
        profile_data = serializer.data
        profile_data['user_type'] = None
        
        if hasattr(user, 'milkman'):
            profile_data['user_type'] = 'milkman'
            profile_data['profile'] = MilkmanSerializer(user.milkman).data
        elif hasattr(user, 'customer_profile'):
            profile_data['user_type'] = 'customer'
            profile_data['profile'] = CustomerSerializer(user.customer_profile).data
        
        return Response(profile_data, status=status.HTTP_200_OK)
    
    def update(self, request, pk=None):
        """Update user profile"""
        user = request.user
        
        if user.id != int(pk):
            return Response({
                'error': 'Unauthorized'
            }, status=status.HTTP_403_FORBIDDEN)
        
        serializer = UserSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

