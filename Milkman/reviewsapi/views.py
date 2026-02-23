from rest_framework import viewsets, permissions, status, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from milkapp.models import Review, Product
from .serializers import (
    ReviewSerializer, ReviewListSerializer, ReviewCreateSerializer
)


class ReviewViewSet(viewsets.ModelViewSet):
    """Reviews API - Create, read, and manage product reviews"""
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['product', 'customer', 'rating']
    search_fields = ['review_text']
    ordering_fields = ['rating', 'created_at']
    ordering = ['-created_at']
    http_method_names = ['get', 'post', 'put', 'patch', 'delete', 'head', 'options']
    
    def get_queryset(self):
        """All users can view reviews, but can only edit their own"""
        return Review.objects.all()
    
    def get_serializer_class(self):
        """Use different serializers for different actions"""
        if self.action == 'list':
            return ReviewListSerializer
        elif self.action == 'create':
            return ReviewCreateSerializer
        return ReviewSerializer
    
    def create(self, request, *args, **kwargs):
        """Create review (Customers only)"""
        if not hasattr(request.user, 'customer_profile'):
            return Response(
                {'error': 'Only customers can create reviews'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        product_id = serializer.validated_data['product'].id
        
        # Check if customer already reviewed this product
        existing_review = Review.objects.filter(
            customer=request.user.customer_profile,
            product_id=product_id
        ).first()
        
        if existing_review:
            return Response(
                {'error': 'You have already reviewed this product'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer.save(customer=request.user.customer_profile)
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    def update(self, request, pk=None, *args, **kwargs):
        """Update review (Owner only)"""
        review = self.get_object()
        
        if review.customer.user != request.user:
            return Response(
                {'error': 'You can only edit your own reviews'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        return super().update(request, pk, *args, **kwargs)
    
    def destroy(self, request, pk=None):
        """Delete review (Owner only)"""
        review = self.get_object()
        
        if review.customer.user != request.user:
            return Response(
                {'error': 'You can only delete your own reviews'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        review.delete()
        return Response(
            {'message': 'Review deleted'},
            status=status.HTTP_204_NO_CONTENT
        )
    
    @action(detail=False, methods=['get'])
    def my_reviews(self, request):
        """Get all reviews by current customer"""
        if not hasattr(request.user, 'customer_profile'):
            return Response(
                {'error': 'Only customers have reviews'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        reviews = Review.objects.filter(customer=request.user.customer_profile)
        serializer = self.get_serializer(reviews, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def top_rated(self, request):
        """Get top-rated products"""
        limit = request.query_params.get('limit', 10)
        
        from django.db.models import Avg
        products = Product.objects.annotate(
            avg_rating=Avg('reviews__rating')
        ).order_by('-avg_rating')[:int(limit)]
        
        data = [
            {
                'id': p.id,
                'name': p.name,
                'avg_rating': p.avg_rating,
                'review_count': p.reviews.count()
            }
            for p in products
        ]
        
        return Response(data)
    
    @action(detail=False, methods=['get'])
    def by_rating(self, request):
        """Get reviews by rating"""
        rating = request.query_params.get('rating')
        if not rating:
            return Response(
                {'error': 'rating parameter required (1-5)'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            rating = int(rating)
            if rating < 1 or rating > 5:
                return Response(
                    {'error': 'Rating must be between 1 and 5'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except ValueError:
            return Response(
                {'error': 'Rating must be an integer'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        reviews = Review.objects.filter(rating=rating)
        serializer = self.get_serializer(reviews, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def product_reviews(self, request):
        """Get all reviews for a specific product"""
        product_id = request.query_params.get('product_id')
        if not product_id:
            return Response(
                {'error': 'product_id parameter required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            product = Product.objects.get(pk=product_id)
        except Product.DoesNotExist:
            return Response(
                {'error': 'Product not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        reviews = Review.objects.filter(product=product)
        serializer = self.get_serializer(reviews, many=True)
        
        from django.db.models import Avg
        avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
        
        return Response({
            'product': {
                'id': product.id,
                'name': product.name,
                'avg_rating': round(avg_rating, 2),
                'total_reviews': reviews.count()
            },
            'reviews': serializer.data
        })
