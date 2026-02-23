from rest_framework import viewsets, permissions, status, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from milkapp.models import Order
from .serializers import (
    OrderSerializer, OrderListSerializer, OrderStatusUpdateSerializer
)


class OrderViewSet(viewsets.ModelViewSet):
    """Order API - List, Retrieve, and Status updates"""
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'delivery_date', 'customer', 'milkman']
    ordering_fields = ['delivery_date', 'created_at']
    http_method_names = ['get', 'post', 'patch', 'head', 'options']
    
    def get_queryset(self):
        """Filter orders based on user role"""
        user = self.request.user
        
        # Customers see their orders
        if hasattr(user, 'customer_profile'):
            return user.customer_profile.orders.all()
        
        # Milkmen see orders of their products
        if hasattr(user, 'milkman'):
            return user.milkman.orders.all()
        
        return Order.objects.none()
    
    def get_serializer_class(self):
        """Use different serializers for different actions"""
        if self.action == 'list':
            return OrderListSerializer
        elif self.action == 'partial_update':
            return OrderStatusUpdateSerializer
        return OrderSerializer
    
    def create(self, request, *args, **kwargs):
        """Orders are created automatically from subscriptions"""
        return Response(
            {'error': 'Orders are created automatically from subscriptions'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    def destroy(self, request, *args, **kwargs):
        """Cannot delete orders"""
        return Response(
            {'error': 'Cannot delete orders'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    def partial_update(self, request, pk=None):
        """Update order status (Milkman only)"""
        order = self.get_object()
        
        if order.milkman.user != request.user:
            return Response(
                {'error': 'Only milkman can update status'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        return super().partial_update(request, pk)
    
    @action(detail=False, methods=['get'])
    def pending(self, request):
        """Get pending orders"""
        orders = self.get_queryset().filter(status='PENDING')
        serializer = self.get_serializer(orders, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def delivered(self, request):
        """Get delivered orders"""
        orders = self.get_queryset().filter(status='DELIVERED')
        serializer = self.get_serializer(orders, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def confirm(self, request, pk=None):
        """Confirm order (Milkman only)"""
        order = self.get_object()
        
        if order.milkman.user != request.user:
            return Response(
                {'error': 'Unauthorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        if order.status != 'PENDING':
            return Response(
                {'error': f'Cannot confirm {order.status} order'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        order.status = 'CONFIRMED'
        order.save()
        
        return Response({
            'message': 'Order confirmed',
            'order_id': order.id,
            'status': order.status
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['post'])
    def mark_for_delivery(self, request, pk=None):
        """Mark order as out for delivery (Milkman only)"""
        order = self.get_object()
        
        if order.milkman.user != request.user:
            return Response(
                {'error': 'Unauthorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        order.status = 'OUT_FOR_DELIVERY'
        order.save()
        
        return Response({
            'message': 'Order marked for delivery',
            'status': order.status
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['post'])
    def mark_delivered(self, request, pk=None):
        """Mark order as delivered (Milkman only)"""
        order = self.get_object()
        
        if order.milkman.user != request.user:
            return Response(
                {'error': 'Unauthorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        order.status = 'DELIVERED'
        order.save()
        
        return Response({
            'message': 'Order marked as delivered',
            'status': order.status
        }, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Cancel order (Milkman only)"""
        order = self.get_object()
        
        if order.milkman.user != request.user:
            return Response(
                {'error': 'Unauthorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        order.status = 'CANCELLED'
        order.save()
        
        return Response({
            'message': 'Order cancelled',
            'status': order.status
        }, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def by_date(self, request):
        """Get orders by delivery date"""
        date = request.query_params.get('date')
        if not date:
            return Response(
                {'error': 'date parameter required (YYYY-MM-DD)'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        orders = self.get_queryset().filter(delivery_date=date)
        serializer = self.get_serializer(orders, many=True)
        return Response(serializer.data)

