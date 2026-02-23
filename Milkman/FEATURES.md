# 📋 MilkMan Platform - Features Documentation

## 🏠 Home Page Features

### Featured Content
- **Featured Products:** Displays 8 latest available products
- **Top Milkmen:** Shows 6 highest-rated milkmen
- **Product Categories:** Quick access to all product categories
- **Call-to-Action:** Buttons for both Register and Browse

### Search & Navigation
- Navigation bar with links to Browse, Products, Dashboard
- Authentication status in navbar
- Gradient styling with responsive design

---

## 👤 Authentication System

### Registration Flow
1. **Choose Role:** Select Milkman or Customer
2. **Create Account:** Username, Email, Password (with validation)
3. **Fill Profile:** Name, Phone, Address, City, State, Pincode, Profile Picture
4. **Auto Login:** Redirects to appropriate dashboard after registration

### Login System
- Auto-detect user type (Milkman vs Customer)
- Redirect to appropriate dashboard
- Password recovery support available
- Session management

### Logout
- Clear session data
- Redirect to home page
- Success message

---

## 🥛 Milkman Features

### Dashboard
**Statistics Cards:**
- Total Products available
- Active Subscriptions
- Total Orders received
- Average Rating (1-5 stars)

**Recent Orders Table:**
- Order ID, Customer name, Status
- Link to view all orders

**Your Products Table:**
- Product name, Price, Availability status
- Link to view all products

**Quick Actions:**
- Manage Products button
- View Subscriptions button
- View Orders button

### Product Management

**Add Product:**
- Select Category (dropdown)
- Enter Name, Description
- Set Quantity and Unit (L, ML, KG, G, Piece)
- Set Price
- Upload Product Image
- Define Delivery Time
- Set Availability Days (Mon-Sun)
- Mark as Available/Unavailable

**Edit Product:**
- Modify all product details
- Update pricing
- Change availability status
- Upload new image

**Delete Product:**
- Confirmation page with product details
- Prevents accidental deletion

### Subscriptions View
- Table showing all customer subscriptions
- Customer name, Frequency, Status, Start date, Total amount
- Filter/search capabilities

### Orders View
- Complete order history
- Order ID, Customer, Product, Delivery Date
- Order Status tracking (Pending, Confirmed, Out for Delivery, Delivered, Cancelled)
- Total price per order

---

## 👥 Customer Features

### Dashboard
**Statistics Cards:**
- Active Subscriptions count
- Total Subscriptions count
- Total Orders count
- Favorite Milkmen count

**Recent Orders:**
- Last 5 orders
- Order ID, Product, Status
- Link to view all orders

**Active Subscriptions:**
- Current subscriptions only
- Product name, Frequency, Status
- Link to manage subscriptions

### Browse Milkmen
- Search by name or location
- View milkman details card:
  - Name, City, State
  - Phone number
  - Star rating (1-5)
  - Number of products
  - Number of customers
  - View Profile button

### Browse Products
- View all available products
- **Filter Options:**
  - Search by product name/description
  - Filter by category (dropdown)
- **Product Card Shows:**
  - Product name
  - Description (truncated)
  - Price
  - Quantity and unit
  - Supplier name
  - Subscribe button

### Subscription Management

**Create Subscription:**
- Select Product (auto-filled or choose)
- Choose Frequency:
  - Daily (every day)
  - Alternate Days (every 2nd day)
  - Weekly (once a week)
  - Custom (specific days)
- Set Quantity per delivery
- Choose Start Date
- Set End Date (optional, for continuous delivery)
- Auto-calculation of total amount
- Submit to create

**View Subscriptions:**
- Card layout showing all subscriptions
- Status badge (Active, Paused, Cancelled)
- Delivery frequency
- Quantity per delivery
- Start date
- Total and Paid amounts
- Cancel button (if active)

**Cancel Subscription:**
- Confirmation page showing:
  - Product details
  - Current status
  - Total amount
  - Amount paid
  - Balance remaining
- Confirm or Go Back options

### Reviews & Ratings

**Leave Review:**
- 5-star rating system with radio buttons
- Review text field (required)
- Emoji-based star display
- Submit to create/update review
- Only one review per milkman per customer

**View Reviews:**
- Customer reviews on Milkman Detail page
- Shows: Reviewer name, Rating (stars), Review text, Date
- Sorted by latest first

---

## 🏪 Milkman Detail Page

### Milkman Information
- Name and profile details
- Location (City, State)
- Contact (Phone, Email)
- Address
- Verification badge (if verified)
- Rating (average stars)
- Total customers count
- Product count
- Write Review button

### Products Section
- All available products from this milkman
- Product cards with price, quantity
- Subscribe Now button on each product

### Reviews Section
- All customer reviews
- Star ratings
- Reviewer names
- Review text
- Dates

---

## 📦 Product Catalog

### Product Listing Page
- Grid layout (3-4 columns, responsive)
- Each product card shows:
  - Product image placeholder
  - Product name
  - Category
  - Price (highlighted)
  - Quantity and unit
  - Supplier name
  - View & Subscribe button

### Product Detail Page
- Large product image
- Full description
- Price and quantity
- Category
- Supplier details (link to profile)
- Delivery time
- Availability days (calendar view)
- Subscribe Now button

---

## 🛒 Subscription System

### Frequency Options
1. **Daily:** Every single day
2. **Alternate Days:** Every other day
3. **Weekly:** Once per week
4. **Custom:** User selects specific days

### Amount Calculation
- Daily: (Price × Number of days)
- Alternate Days: (Price × Days/2)
- Weekly: (Price × Number of weeks)
- Displayed before creating subscription

### Status Tracking
- **Active:** Currently running
- **Paused:** Temporarily stopped
- **Cancelled:** Ended by customer

### Flexible Duration
- Start Date: Required
- End Date: Optional (blank = continuous)

---

## 📊 Admin Features

### User Management
- View all users
- Create admin users
- Search users
- Filter by group

### Milkman Management
- List all milkmen
- Filter by verification status, city, state
- Search by name, phone, email
- Mark as verified
- View customer count
- View average rating

### Customer Management
- List all customers
- Filter by city, state
- Search by contact details
- View subscription count

### Product Management
- List all products
- Filter by category, availability
- Search by name, description
- Sort by price
- View by milkman

### Subscription Management
- Monitor all subscriptions
- Filter by status, frequency
- View customer and milkman details
- Track total and paid amounts

### Order Management
- Complete order history
- Filter by status, delivery date
- Search by customer name

### Review Management
- View all reviews
- Filter by rating
- Search by reviewer or milkman

### Category Management
- Add/Edit/Delete product categories
- Set category descriptions
- Icon/emoji assignment

---

## 🎨 UI/UX Features

### Design Elements
- **Gradients:** Smooth color transitions
- **Cards:** Elevated with shadows and hover effects
- **Buttons:** Rounded with hover animations
- **Forms:** Clean with Bootstrap styling
- **Tables:** Striped with hover effects
- **Badges:** Color-coded by status

### Responsive Design
- Mobile-first approach
- Breakpoints for tablets and desktops
- Touch-friendly buttons
- Full-width forms on mobile
- Grid layout adapts to screen size

### Icons
- Font Awesome icons throughout
- Visual indicators for actions
- Status icons (checkmarks, alerts)
- Category icons (emojis)

---

## 🔒 Security Features

### Authentication
- Password hashing (Django's built-in)
- Session management
- CSRF protection on forms
- Login required decorators

### Authorization
- Role-based access (Milkman vs Customer)
- User can only edit their own data
- Admin-only features
- Object-level permissions

### Data Validation
- Form field validation
- Email format checking
- Required field checks
- File upload validation

---

## 📱 Mobile Responsiveness

### Breakpoints Handled
- **Mobile:** < 576px
- **Tablet:** 576px - 768px
- **Desktop:** > 768px

### Mobile Optimizations
- Touch-friendly buttons (44px minimum)
- Stack layout on small screens
- Readable font sizes
- Full-width cards and forms
- Hamburger menu for navigation

---

## 🔄 Data Flow Examples

### Customer Subscription Flow
1. Browse Products → Search/Filter
2. Click Product → View Details
3. Click Subscribe → Create Subscription
4. Select Frequency & Dates
5. Submit → Subscription Created
6. View in Dashboard → Dashboard → My Subscriptions
7. Can Cancel Anytime

### Milkman Setup Flow
1. Register → Fill Profile
2. Dashboard → Add Product
3. Select Category
4. Enter Details & Price
5. Submit → Product Listed
6. Customers Can See & Subscribe
7. View Subscriptions & Orders in Dashboard

---

## 📈 Statistics Tracked

### Milkman Stats
- Total products
- Total subscriptions
- Total orders
- Average customer rating
- Total customer count
- Verification status

### Customer Stats
- Active subscriptions
- Total subscriptions
- Total orders
- Favorite milkmen count

### Product Stats
- Availability status
- Delivery time
- Availability days
- Price per unit
- Category assignment

---

## 🎯 Key User Paths

### Path 1: Milkman Registration to First Product
1. Register Page → Select Milkman → Fill Details
2. Dashboard → Add Product → Fill Form
3. Submit → Product Listed on Platform

### Path 2: Customer Registration to First Subscription
1. Register Page → Select Customer → Fill Details
2. Home/Browse → Select Product → Subscribe Now
3. Fill Subscription Details → Submit
4. Subscription Active → View in Dashboard

### Path 3: Leave Review
1. Milkman Detail Page → Write Review Button
2. Select Rating (stars) → Enter Review Text
3. Submit → Review Visible to Others

