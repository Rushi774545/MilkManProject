# MilkMan - Dairy Delivery Platform

A complete Django-based platform for dairy product suppliers (Milkmen) and customers to connect, manage subscriptions, and handle deliveries.

## 🎯 Features

### For Milkmen (Suppliers)
- ✅ Create and manage profile with availability and contact details
- ✅ Add and manage dairy products with pricing and availability
- ✅ View subscriptions and orders
- ✅ Track customer deliveries
- ✅ Receive and view customer reviews and ratings

### For Customers
- ✅ Browse available milkmen and their products
- ✅ Search and filter by category
- ✅ Create flexible subscriptions (Daily, Weekly, Alternate Days, Custom)
- ✅ Track orders and delivery status
- ✅ Leave reviews and ratings
- ✅ Manage subscriptions

### General Features
- ✅ Beautiful responsive UI with Bootstrap 5
- ✅ User authentication and authorization
- ✅ SQLite database for data persistence
- ✅ Real-time status updates
- ✅ Admin panel for management

## 📊 Database Models

### 1. **User** (Django's built-in)
- Username, Email, Password
- Links to Milkman or Customer profiles

### 2. **Milkman** (Supplier)
- Name, Phone, Email
- Address, City, State, Pincode
- Profile picture, Rating, Verification status
- Total customers count

### 3. **Customer**
- Name, Phone, Email
- Address, City, State, Pincode
- Profile picture
- Preferred milkmen (M2M)
- Rating

### 4. **Product** (Dairy Products)
- Name, Description, Category
- Quantity, Unit (L, ML, KG, G, Piece)
- Price
- Availability status
- Delivery time
- Availability days (Monday-Sunday)
- Image

### 5. **Category** (Product Types)
- Name (Milk, Curd, Paneer, Ghee, etc.)
- Description
- Icon/Emoji

### 6. **Subscription**
- Customer ← → Product ← → Milkman
- Frequency (Daily, Weekly, Alternate Days, Custom)
- Quantity per delivery
- Status (Active, Paused, Cancelled)
- Start and End dates
- Total and paid amounts

### 7. **Order** (Delivery History)
- Subscription, Customer, Milkman, Product
- Quantity, Price, Total Price
- Delivery date and status
- Delivery notes

### 8. **Review**
- Customer ← → Milkman
- Rating (1-5 stars)
- Review text
- Creation timestamp

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Django 5.1.3
- pip

### Installation

1. **Navigate to project directory:**
   ```bash
   cd "r:\Intern Biz\DJango_Milkman\Milkman"
   ```

2. **Activate virtual environment:**
   ```bash
   # Windows
   env\Scripts\activate
   ```

3. **Install dependencies (if needed):**
   ```bash
   pip install django
   ```

4. **Run migrations (already done):**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Populate initial categories (already done):**
   ```bash
   python manage.py populate_data
   ```

6. **Create superuser for admin:**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run development server:**
   ```bash
   python manage.py runserver
   ```

8. **Access the application:**
   - Home: http://localhost:8000/
   - Admin: http://localhost:8000/admin/

## 📁 Project Structure

```
Milkman/
├── Milkman/                    # Project settings
│   ├── settings.py            # Configuration
│   ├── urls.py                # Main URL routing
│   └── wsgi.py                # WSGI application
├── milkapp/                   # Main application
│   ├── models.py              # Database models
│   ├── views.py               # View functions
│   ├── forms.py               # Django forms
│   ├── admin.py               # Admin configuration
│   ├── urls.py                # App URL routing
│   └── migrations/            # Database migrations
├── templates/                 # HTML templates
│   ├── base.html              # Base template with navbar
│   ├── home.html              # Home page
│   ├── login.html             # Login page
│   ├── register_*.html        # Registration pages
│   ├── products_list.html     # Products browsing
│   ├── browse_milkmen.html    # Milkmen browsing
│   ├── milkman/               # Milkman-specific templates
│   │   ├── dashboard.html     # Milkman dashboard
│   │   ├── products.html      # Manage products
│   │   ├── add_product.html   # Add product form
│   │   ├── subscriptions.html # View subscriptions
│   │   └── orders.html        # View orders
│   └── customer/              # Customer-specific templates
│       ├── dashboard.html     # Customer dashboard
│       ├── subscriptions.html # Manage subscriptions
│       └── orders.html        # View orders
├── static/                    # CSS, JS, images
├── manage.py                  # Django management script
└── db.sqlite3                 # SQLite database
```

## 🎨 User Interface

### Navigation Flow

**For New Users:**
1. Register → Choose Role (Milkman/Customer) → Create Profile
2. Navigate to home, browse products/milkmen
3. Create subscriptions (customers) or manage products (milkmen)

**For Existing Users:**
1. Login → Dashboard → Perform actions based on role

### Key Pages

- **Home** - Featured products, categories, top milkmen
- **Browse Milkmen** - Search and filter verified suppliers
- **Browse Products** - Filter by category, search
- **Milkman Detail** - View products, reviews, contact
- **Product Detail** - Full details, subscribe option
- **Milkman Dashboard** - Stats, recent orders, product management
- **Customer Dashboard** - Active subscriptions, orders, stats
- **Admin Panel** - Manage all data

## 🔐 Authentication & Authorization

- OAuth not implemented (built-in Django auth)
- Each user has either Milkman OR Customer profile
- Dashboard redirects based on user type
- Login required for certain actions
- CSRF protection enabled
- Password validation enforced

## 💾 Data Storage

- **Database:** SQLite3 (db.sqlite3)
- **Media Files:** Stored in `media/` directory
  - Milkman profiles: `media/milkman_profiles/`
  - Customer profiles: `media/customer_profiles/`
  - Product images: `media/products/`

## 🎯 Recent Implementations

### Models Created:
✅ Category, Milkman, Customer, Product
✅ Subscription, Review, Order

### Views Created:
✅ Home, Registration, Login/Logout
✅ Milkman Dashboard & Management (Products, Orders, Subscriptions)
✅ Customer Dashboard & Management (Orders, Subscriptions)
✅ Product Browsing & Details
✅ Subscription Management
✅ Review System

### Templates Created:
✅ Base template with Bootstrap 5
✅ 20+ HTML templates with responsive design
✅ Beautiful gradient backgrounds and cards
✅ Mobile-friendly navigation

### Admin Configuration:
✅ All models registered in admin
✅ Custom admin display options
✅ Filtering and searching enabled

## 🔧 Configuration Files Modified

1. **settings.py** - Added milkapp, configured static/media files
2. **urls.py** - Added milkapp URLs, media serving
3. **models.py** - Created all database models
4. **views.py** - Implemented all business logic
5. **forms.py** - Created user-friendly forms
6. **admin.py** - Configured admin interface

## 📝 Usage Examples

### Register as Milkman:
1. Click "Register" → Choose "Milkman"
2. Enter username, email, password
3. Fill in personal details (name, phone, address)
4. Submit → Login with credentials
5. Go to Dashboard → Add Products

### Register as Customer:
1. Click "Register" → Choose "Customer"
2. Enter username, email, password
3. Fill in personal details
4. Submit → Login with credentials
5. Browse Milkmen → View Products → Subscribe

### Add Product (Milkman):
1. Login as milkman
2. Dashboard → Add Product
3. Select category, name, description
4. Set price, quantity, unit
5. Set availability days and delivery time
6. Submit

### Create Subscription (Customer):
1. Login as customer
2. Browse Products or View Milkman
3. Click on Product → Subscribe Now
4. Select frequency and quantity
5. Choose start date
6. Submit → Subscription created!

## 🎨 Styling

- **Framework:** Bootstrap 5.3.0
- **Icons:** Font Awesome 6.4.0
- **Custom Colors:**
  - Primary: #FF6B6B (Red)
  - Secondary: #4ECDC4 (Teal)
  - Success: #95E1D3 (Mint)
  - Warning: #FFD93D (Yellow)
- **Fonts:** Segoe UI, Google Fonts
- **Responsive:** Mobile-first design

## 🚧 Future Enhancements

- [ ] Payment gateway integration
- [ ] Email notifications
- [ ] SMS alerts
- [ ] Map integration for location
- [ ] Real-time tracking
- [ ] Analytics dashboard
- [ ] Mobile app
- [ ] Two-factor authentication
- [ ] Email verification
- [ ] Advanced reporting

## 🐛 Known Issues

- Static files warning on runserver (resolved by creating static dir)
- No image optimization for large uploads
- No payment processing yet

## 📞 Support

For issues or questions, please refer to Django documentation:
- Django Docs: https://docs.djangoproject.com/
- Django Forms: https://docs.djangoproject.com/en/5.1/topics/forms/
- Django Models: https://docs.djangoproject.com/en/5.1/topics/db/models/

## 📄 License

This project is open source and available for educational purposes.

## ✨ Technology Stack

- **Backend:** Django 5.1.3, Python 3.10+
- **Database:** SQLite3
- **Frontend:** Bootstrap 5, HTML5, CSS3, JavaScript
- **Forms:** Django Forms with Bootstrap styling

---

**Version:** 1.0  
**Created:** February 2026  
**Status:** ✅ Ready to Deploy

