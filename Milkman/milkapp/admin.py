from django.contrib import admin
from .models import Category, Milkman, Product, Customer, Subscription, Review, Order


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon', 'created_at')
    search_fields = ('name',)


@admin.register(Milkman)
class MilkmanAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'city', 'rating', 'is_verified', 'total_customers')
    list_filter = ('is_verified', 'city', 'state')
    search_fields = ('name', 'phone', 'email', 'city')
    readonly_fields = ('created_at', 'updated_at', 'rating', 'total_customers')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'milkman', 'category', 'price', 'quantity', 'unit', 'is_available')
    list_filter = ('category', 'is_available', 'unit')
    search_fields = ('name', 'description', 'milkman__name')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'city', 'rating')
    list_filter = ('city', 'state')
    search_fields = ('name', 'phone', 'email', 'city')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'product', 'milkman', 'frequency', 'status', 'start_date')
    list_filter = ('status', 'frequency', 'start_date')
    search_fields = ('customer__name', 'product__name', 'milkman__name')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('customer', 'milkman', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('customer__name', 'milkman__name')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'product', 'delivery_date', 'status', 'total_price')
    list_filter = ('status', 'delivery_date')
    search_fields = ('customer__name', 'product__name')
    readonly_fields = ('created_at', 'updated_at')
