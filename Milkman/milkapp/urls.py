from django.urls import path
from . import views

urlpatterns = [
    # Home and auth
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('register/milkman/', views.register_milkman, name='register_milkman'),
    path('register/customer/', views.register_customer, name='register_customer'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Milkman URLs
    path('milkman/dashboard/', views.milkman_dashboard, name='milkman_dashboard'),
    path('milkman/products/', views.milkman_products, name='milkman_products'),
    path('milkman/add-product/', views.add_product, name='add_product'),
    path('milkman/product/<int:pk>/edit/', views.edit_product, name='edit_product'),
    path('milkman/product/<int:pk>/delete/', views.delete_product, name='delete_product'),
    path('milkman/subscriptions/', views.milkman_subscriptions, name='milkman_subscriptions'),
    path('milkman/orders/', views.milkman_orders, name='milkman_orders'),
    
    # Customer URLs
    path('customer/dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('customer/subscriptions/', views.customer_subscriptions, name='customer_subscriptions'),
    path('customer/orders/', views.customer_orders, name='customer_orders'),
    path('subscription/<int:pk>/cancel/', views.cancel_subscription, name='cancel_subscription'),
    
    # Public URLs
    path('browse/', views.browse_milkmen, name='browse_milkmen'),
    path('milkman/<int:pk>/', views.milkman_detail, name='milkman_detail'),
    path('milkman/<int:milkman_pk>/review/', views.add_review, name='add_review'),
    path('products/', views.products_list, name='products_list'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('product/<int:product_pk>/subscribe/', views.create_subscription, name='create_subscription'),
]
