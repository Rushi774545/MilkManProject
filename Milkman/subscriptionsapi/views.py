from rest_framework import viewsets, permissions, status, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from milkapp.models import Subscription
from .serializers import (
    SubscriptionSerializer, SubscriptionCreateSerializer, SubscriptionListSerializer
)


class SubscriptionViewSet(viewsets.ModelViewSet):
    """Subscription API - CRUD operations"""
    serializer_class = SubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'frequency', 'customer', 'milkman']
    ordering_fields = ['start_date', 'created_at']
    
    def get_queryset(self):
        """Filter subscriptions based on user role"""
        user = self.user
        
        # Customers see their subscriptions
        if hasattr(user, 'customer_profile'):
            return user.customer_profile.subscriptions.all()
        
        # Milkmen see subscriptions of their products
        if hasattr(user, 'milkman'):
            return user.milkman.subscriptions.all()
        
        return Subscription.objects.none()
    
    def get_serializer_class(self):
        """Use different serializers for different actions"""
        if self.action == 'create':
            return SubscriptionCreateSerializer
        elif self.action == 'list':
            return SubscriptionListSerializer
        return SubscriptionSerializer
    
    def create(self, request, *args, **kwargs):
        """Create new subscription (Customer only)"""
        if not hasattr(request.user, 'customer_profile'):
            return Response(
                {'error': 'Only customers can create subscriptions'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().create(request, *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        """Update subscription (Customer only)"""
        subscription = self.get_object()
        if subscription.customer.user != request.user:
            return Response(
                {'error': 'Unauthorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """Delete subscription (Customer only)"""
        subscription = self.get_object()
        if subscription.customer.user != request.user:
            return Response(
                {'error': 'Unauthorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().destroy(request, *args, **kwargs)
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Cancel subscription"""
        subscription = self.get_object()
        
        if subscription.customer.user != request.user:
            return Response(
                {'error': 'Unauthorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        subscription.status = 'CANCELLED'
        subscription.save()
        
        return Response({
            'message': 'Subscription cancelled successfully',
            'subscription_id': subscription.id
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['post'])
    def pause(self, request, pk=None):
        """Pause subscription"""
        subscription = self.get_object()
        
        if subscription.customer.user != request.user:
            return Response(
                {'error': 'Unauthorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        subscription.status = 'PAUSED'
        subscription.save()
        
        return Response({
            'message': 'Subscription paused successfully'
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['post'])
    def resume(self, request, pk=None):
        """Resume subscription"""
        subscription = self.get_object()
        
        if subscription.customer.user != request.user:
            return Response(
                {'error': 'Unauthorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        subscription.status = 'ACTIVE'
        subscription.save()
        
        return Response({
            'message': 'Subscription resumed successfully'
        }, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        """Get active subscriptions"""
        subscriptions = self.get_queryset().filter(status='ACTIVE')
        serializer = self.get_serializer(subscriptions, many=True)
        return Response(serializer.data)

