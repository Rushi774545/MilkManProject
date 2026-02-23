from django.db import models
from django.core.validators import URLValidator
from django.utils import timezone

class Category(models.Model):
    """Product Category (e.g., Milk, Paneer, Butter, Curd, etc.)"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, default='💧', help_text="Emoji or icon name")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Milkman(models.Model):
    """Milkman/Supplier Profile"""
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    profile_picture = models.ImageField(upload_to='milkman_profiles/', blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    rating = models.FloatField(default=0, help_text="Average rating out of 5")
    total_customers = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-rating', '-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.phone}"


class Product(models.Model):
    """Dairy Products"""
    UNIT_CHOICES = [
        ('L', 'Liter'),
        ('ML', 'Milliliter'),
        ('KG', 'Kilogram'),
        ('G', 'Gram'),
        ('PIECE', 'Piece'),
    ]
    
    milkman = models.ForeignKey(Milkman, on_delete=models.CASCADE, related_name='products')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='products')
    name = models.CharField(max_length=100)
    description = models.TextField()
    quantity = models.FloatField(help_text="Quantity of single unit")
    unit = models.CharField(max_length=10, choices=UNIT_CHOICES, default='L')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    availability_days = models.CharField(
        max_length=100, 
        default='Monday,Tuesday,Wednesday,Thursday,Friday,Saturday,Sunday',
        help_text="Days available (comma-separated)"
    )
    delivery_time = models.TimeField(default='06:00', help_text="Delivery time")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['category', 'name']
        unique_together = ('milkman', 'name')
    
    def __str__(self):
        return f"{self.name} ({self.quantity} {self.unit})"


class Customer(models.Model):
    """Customer Profile"""
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE, related_name='customer_profile')
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    profile_picture = models.ImageField(upload_to='customer_profiles/', blank=True, null=True)
    preferred_milkmen = models.ManyToManyField(Milkman, blank=True, related_name='customers')
    rating = models.FloatField(default=0, help_text="Average rating of customer for milkmen")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.phone}"


class Subscription(models.Model):
    """Subscription Plans"""
    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('PAUSED', 'Paused'),
        ('CANCELLED', 'Cancelled'),
    ]
    
    FREQUENCY_CHOICES = [
        ('DAILY', 'Daily'),
        ('ALTERNATE_DAYS', 'Every Alternate Day'),
        ('WEEKLY', 'Weekly'),
        ('CUSTOM', 'Custom Days'),
    ]
    
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='subscriptions')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='subscriptions')
    milkman = models.ForeignKey(Milkman, on_delete=models.CASCADE, related_name='subscriptions')
    
    frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES, default='DAILY')
    quantity = models.FloatField(default=1, help_text="Quantity per delivery")
    custom_days = models.CharField(
        max_length=100, 
        blank=True,
        help_text="Comma-separated day names (e.g., Monday,Wednesday,Friday)"
    )
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE')
    
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True, help_text="Leave blank for no end date")
    
    total_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    amount_paid = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ('customer', 'product', 'milkman')
    
    def __str__(self):
        return f"{self.customer.name} - {self.product.name} ({self.frequency})"
    
    def calculate_total_amount(self):
        """Calculate total amount for subscription period"""
        if self.frequency == 'DAILY':
            days = (self.end_date - self.start_date).days if self.end_date else 30
            self.total_amount = float(self.price_per_unit) * days
        elif self.frequency == 'ALTERNATE_DAYS':
            days = (self.end_date - self.start_date).days if self.end_date else 30
            self.total_amount = float(self.price_per_unit) * (days // 2)
        elif self.frequency == 'WEEKLY':
            week_count = (self.end_date - self.start_date).days // 7 if self.end_date else 4
            self.total_amount = float(self.price_per_unit) * week_count
        
        return self.total_amount


class Review(models.Model):
    """Reviews and Ratings"""
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='reviews_given')
    milkman = models.ForeignKey(Milkman, on_delete=models.CASCADE, related_name='reviews_received')
    
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    review_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ('customer', 'milkman')
    
    def __str__(self):
        return f"Review by {self.customer.name} for {self.milkman.name} - {self.rating}★"


class Order(models.Model):
    """Order History and Delivery Tracking"""
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('OUT_FOR_DELIVERY', 'Out for Delivery'),
        ('DELIVERED', 'Delivered'),
        ('CANCELLED', 'Cancelled'),
    ]
    
    subscription = models.ForeignKey(Subscription, on_delete=models.CASCADE, related_name='orders')
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
    milkman = models.ForeignKey(Milkman, on_delete=models.CASCADE, related_name='orders')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    
    quantity = models.FloatField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    delivery_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    
    delivery_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-delivery_date']
    
    def __str__(self):
        return f"Order #{self.id} - {self.customer.name} - {self.delivery_date}"
