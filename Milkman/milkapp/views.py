from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.db.models import Q, Avg, Count
from .models import Milkman, Customer, Product, Category, Subscription, Review, Order
from .forms import (
    MilkmanRegistrationForm, ProductForm, CustomerRegistrationForm,
    SubscriptionForm, ReviewForm, UserRegistrationForm
)


def home(request):
    """Home page with featured milkmen and products"""
    milkmen = Milkman.objects.filter(is_verified=True).annotate(
        avg_rating=Avg('reviews_received__rating'),
        product_count=Count('products')
    )[:6]
    categories = Category.objects.all()
    featured_products = Product.objects.filter(is_available=True)[:8]
    
    context = {
        'milkmen': milkmen,
        'categories': categories,
        'featured_products': featured_products,
    }
    return render(request, 'home.html', context)


def register(request):
    """User registration - Choose role"""
    if request.method == 'POST':
        role = request.POST.get('role')
        
        if role == 'milkman':
            return redirect('register_milkman')
        elif role == 'customer':
            return redirect('register_customer')
    
    return render(request, 'register_role.html')


def register_milkman(request):
    """Milkman registration"""
    if request.method == 'POST':
        user_form = UserRegistrationForm(request.POST)
        milkman_form = MilkmanRegistrationForm(request.POST, request.FILES)
        
        if user_form.is_valid() and milkman_form.is_valid():
            # Create user
            user = User.objects.create_user(
                username=user_form.cleaned_data['username'],
                email=user_form.cleaned_data['email'],
                password=user_form.cleaned_data['password']
            )
            
            # Create milkman profile
            milkman = milkman_form.save(commit=False)
            milkman.user = user
            milkman.save()
            
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
    else:
        user_form = UserRegistrationForm()
        milkman_form = MilkmanRegistrationForm()
    
    return render(request, 'register_milkman.html', {
        'user_form': user_form,
        'milkman_form': milkman_form
    })


def register_customer(request):
    """Customer registration"""
    if request.method == 'POST':
        user_form = UserRegistrationForm(request.POST)
        customer_form = CustomerRegistrationForm(request.POST, request.FILES)
        
        if user_form.is_valid() and customer_form.is_valid():
            # Create user
            user = User.objects.create_user(
                username=user_form.cleaned_data['username'],
                email=user_form.cleaned_data['email'],
                password=user_form.cleaned_data['password']
            )
            
            # Create customer profile
            customer = customer_form.save(commit=False)
            customer.user = user
            customer.save()
            
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
    else:
        user_form = UserRegistrationForm()
        customer_form = CustomerRegistrationForm()
    
    return render(request, 'register_customer.html', {
        'user_form': user_form,
        'customer_form': customer_form
    })


def login_view(request):
    """User login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            # Redirect based on user type
            if hasattr(user, 'milkman'):
                return redirect('milkman_dashboard')
            elif hasattr(user, 'customer_profile'):
                return redirect('customer_dashboard')
        else:
            messages.error(request, 'Invalid credentials')
    
    return render(request, 'login.html')


def logout_view(request):
    """User logout"""
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('home')


# Milkman Views
@login_required(login_url='login')
def milkman_dashboard(request):
    """Milkman dashboard"""
    try:
        milkman = request.user.milkman
    except:
        return redirect('home')
    
    products = milkman.products.all()
    subscriptions = milkman.subscriptions.all()
    orders = milkman.orders.all()
    
    context = {
        'milkman': milkman,
        'products_count': products.count(),
        'subscriptions_count': subscriptions.count(),
        'orders_count': orders.count(),
        'recent_orders': orders[:5],
        'products': products[:5],
    }
    return render(request, 'milkman/dashboard.html', context)


@login_required(login_url='login')
def add_product(request):
    """Add new product"""
    try:
        milkman = request.user.milkman
    except:
        return redirect('home')
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.milkman = milkman
            product.save()
            messages.success(request, 'Product added successfully!')
            return redirect('milkman_products')
    else:
        form = ProductForm()
    
    return render(request, 'milkman/add_product.html', {'form': form})


@login_required(login_url='login')
def milkman_products(request):
    """View and manage products"""
    try:
        milkman = request.user.milkman
    except:
        return redirect('home')
    
    products = milkman.products.all()
    
    return render(request, 'milkman/products.html', {'products': products})


@login_required(login_url='login')
def edit_product(request, pk):
    """Edit product"""
    product = get_object_or_404(Product, pk=pk)
    
    if product.milkman.user != request.user:
        messages.error(request, 'Unauthorized access!')
        return redirect('home')
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('milkman_products')
    else:
        form = ProductForm(instance=product)
    
    return render(request, 'milkman/edit_product.html', {'form': form, 'product': product})


@login_required(login_url='login')
def delete_product(request, pk):
    """Delete product"""
    product = get_object_or_404(Product, pk=pk)
    
    if product.milkman.user != request.user:
        messages.error(request, 'Unauthorized access!')
        return redirect('home')
    
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('milkman_products')
    
    return render(request, 'milkman/delete_product.html', {'product': product})


@login_required(login_url='login')
def milkman_subscriptions(request):
    """View subscriptions"""
    try:
        milkman = request.user.milkman
    except:
        return redirect('home')
    
    subscriptions = milkman.subscriptions.all()
    
    return render(request, 'milkman/subscriptions.html', {'subscriptions': subscriptions})


@login_required(login_url='login')
def milkman_orders(request):
    """View orders"""
    try:
        milkman = request.user.milkman
    except:
        return redirect('home')
    
    orders = milkman.orders.all()
    
    return render(request, 'milkman/orders.html', {'orders': orders})


# Customer Views
@login_required(login_url='login')
def customer_dashboard(request):
    """Customer dashboard"""
    try:
        customer = request.user.customer_profile
    except:
        return redirect('home')
    
    subscriptions = customer.subscriptions.all()
    orders = customer.orders.all()
    
    context = {
        'customer': customer,
        'subscriptions_count': subscriptions.count(),
        'orders_count': orders.count(),
        'active_subscriptions': subscriptions.filter(status='ACTIVE').count(),
        'recent_orders': orders[:5],
        'subscriptions': subscriptions[:5],
    }
    return render(request, 'customer/dashboard.html', context)


def browse_milkmen(request):
    """Browse all milkmen and their products"""
    search_query = request.GET.get('search', '')
    category_filter = request.GET.get('category', '')
    
    milkmen = Milkman.objects.filter(is_verified=True).annotate(
        avg_rating=Avg('reviews_received__rating'),
        product_count=Count('products')
    )
    
    if search_query:
        milkmen = milkmen.filter(
            Q(name__icontains=search_query) |
            Q(city__icontains=search_query) |
            Q(products__name__icontains=search_query)
        ).distinct()
    
    categories = Category.objects.all()
    
    context = {
        'milkmen': milkmen,
        'categories': categories,
        'search_query': search_query,
        'category_filter': category_filter,
    }
    return render(request, 'browse_milkmen.html', context)


@login_required(login_url='login')
def milkman_detail(request, pk):
    """Detailed view of milkman and their products"""
    milkman = get_object_or_404(Milkman, pk=pk)
    products = milkman.products.filter(is_available=True)
    reviews = milkman.reviews_received.all()
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    
    context = {
        'milkman': milkman,
        'products': products,
        'reviews': reviews,
        'avg_rating': avg_rating,
    }
    return render(request, 'milkman_detail.html', context)


@login_required(login_url='login')
def create_subscription(request, product_pk):
    """Create a subscription"""
    try:
        customer = request.user.customer_profile
    except:
        messages.error(request, 'Please create a customer profile first!')
        return redirect('home')
    
    product = get_object_or_404(Product, pk=product_pk)
    
    if request.method == 'POST':
        form = SubscriptionForm(request.POST)
        if form.is_valid():
            subscription = form.save(commit=False)
            subscription.customer = customer
            subscription.milkman = product.milkman
            subscription.price_per_unit = product.price
            subscription.calculate_total_amount()
            subscription.save()
            
            messages.success(request, 'Subscription created successfully!')
            return redirect('customer_dashboard')
    else:
        form = SubscriptionForm()
        form.fields['product'].queryset = milkman.products.filter(is_available=True)
    
    context = {
        'form': form,
        'product': product,
    }
    return render(request, 'create_subscription.html', context)


@login_required(login_url='login')
def customer_subscriptions(request):
    """View customer subscriptions"""
    try:
        customer = request.user.customer_profile
    except:
        return redirect('home')
    
    subscriptions = customer.subscriptions.all()
    
    return render(request, 'customer/subscriptions.html', {'subscriptions': subscriptions})


@login_required(login_url='login')
def customer_orders(request):
    """View customer orders"""
    try:
        customer = request.user.customer_profile
    except:
        return redirect('home')
    
    orders = customer.orders.all()
    
    return render(request, 'customer/orders.html', {'orders': orders})


@login_required(login_url='login')
def cancel_subscription(request, pk):
    """Cancel subscription"""
    subscription = get_object_or_404(Subscription, pk=pk)
    
    try:
        customer = request.user.customer_profile
        if subscription.customer != customer:
            messages.error(request, 'Unauthorized access!')
            return redirect('home')
    except:
        return redirect('home')
    
    if request.method == 'POST':
        subscription.status = 'CANCELLED'
        subscription.save()
        messages.success(request, 'Subscription cancelled!')
        return redirect('customer_subscriptions')
    
    return render(request, 'customer/cancel_subscription.html', {'subscription': subscription})


@login_required(login_url='login')
def add_review(request, milkman_pk):
    """Add review for milkman"""
    try:
        customer = request.user.customer_profile
    except:
        return redirect('home')
    
    milkman = get_object_or_404(Milkman, pk=milkman_pk)
    
    # Check if review already exists
    existing_review = Review.objects.filter(customer=customer, milkman=milkman).first()
    
    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=existing_review)
        if form.is_valid():
            review = form.save(commit=False)
            review.customer = customer
            review.milkman = milkman
            review.save()
            
            messages.success(request, 'Review added/updated successfully!')
            return redirect('milkman_detail', pk=milkman.pk)
    else:
        form = ReviewForm(instance=existing_review)
    
    return render(request, 'add_review.html', {'form': form, 'milkman': milkman})


def products_list(request):
    """List all available products"""
    category_filter = request.GET.get('category', '')
    search_query = request.GET.get('search', '')
    
    products = Product.objects.filter(is_available=True)
    
    if category_filter:
        products = products.filter(category_id=category_filter)
    
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    categories = Category.objects.all()
    
    context = {
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'category_filter': category_filter,
    }
    return render(request, 'products_list.html', context)


def product_detail(request, pk):
    """Product detail view"""
    product = get_object_or_404(Product, pk=pk)
    
    context = {
        'product': product,
        'milkman': product.milkman,
    }
    return render(request, 'product_detail.html', context)
