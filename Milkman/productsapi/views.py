from rest_framework import viewsets, permissions, status, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from milkapp.models import Product, Category
from .serializers import ProductSerializer, ProductListSerializer, CategorySerializer


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """Category API - List and Retrieve"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]
    
    def list(self, request, *args, **kwargs):
        """Get all categories"""
        return super().list(request, *args, **kwargs)


class ProductViewSet(viewsets.ModelViewSet):
    """Product API - CRUD operations"""
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'is_available', 'milkman']
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'created_at', 'name']
    
    def get_queryset(self):
        """Filter products based on user role"""
        user = self.user
        
        # Milkmen see only their products
        if hasattr(user, 'milkman'):
            return user.milkman.products.all()
        
        # Customers see all available products
        return Product.objects.filter(is_available=True)
    
    def get_serializer_class(self):
        """Use list serializer for list action"""
        if self.action == 'list':
            return ProductListSerializer
        return ProductSerializer
    
    def create(self, request, *args, **kwargs):
        """Create new product (Milkman only)"""
        if not hasattr(request.user, 'milkman'):
            return Response(
                {'error': 'Only milkmen can create products'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().create(request, *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        """Update product (Milkman only)"""
        product = self.get_object()
        if product.milkman.user != request.user:
            return Response(
                {'error': 'Unauthorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """Delete product (Milkman only)"""
        product = self.get_object()
        if product.milkman.user != request.user:
            return Response(
                {'error': 'Unauthorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().destroy(request, *args, **kwargs)
    
    @action(detail=False, methods=['get'])
    def by_category(self, request):
        """Get products by category"""
        category_id = request.query_params.get('category_id')
        if not category_id:
            return Response(
                {'error': 'category_id required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        products = self.get_queryset().filter(category_id=category_id)
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_milkman(self, request):
        """Get products by milkman"""
        milkman_id = request.query_params.get('milkman_id')
        if not milkman_id:
            return Response(
                {'error': 'milkman_id required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        products = Product.objects.filter(
            milkman_id=milkman_id,
            is_available=True
        )
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)

