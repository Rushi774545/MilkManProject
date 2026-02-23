# Milkman REST API Documentation

## Base URL
```
http://localhost:8000/api/
```

## Authentication
All API endpoints require authentication via Django's SessionAuthentication.

### Login
- **Endpoint:** `POST /api/auth/register-view/login/`
- **Body:**
```json
{
  "username": "your_username",
  "password": "your_password"
}
```
- **Response:**
```json
{
  "user_id": 1,
  "username": "user",
  "user_type": "customer",
  "message": "Login successful"
}
```

### Logout
- **Endpoint:** `POST /api/auth/logout-view/logout/`
- **Response:** `{"message": "Logout successful"}`

### Register
- **Endpoint:** `POST /api/auth/register-view/register/`
- **Body:**
```json
{
  "username": "new_user",
  "password": "secure_password",
  "email": "user@example.com",
  "user_type": "customer",
  "first_name": "John",
  "last_name": "Doe",
  "phone_number": "9876543210",
  "address": "123 Main St"
}
```

### Get Profile
- **Endpoint:** `GET /api/auth/user-profile-view/`

### Update Profile
- **Endpoint:** `PATCH /api/auth/user-profile-view/{id}/`

---

## Products API (`/api/products/`)

### List Categories
- **Endpoint:** `GET /api/products/category/`
- **Response:**
```json
{
  "count": 5,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Fresh Milk",
      "description": "Pasteurized dairy milk"
    }
  ]
}
```

### List Products
- **Endpoint:** `GET /api/products/product/`
- **Query Parameters:**
  - `category={category_id}` - Filter by category
  - `available={true/false}` - Filter by availability
  - `milkman={milkman_id}` - Filter by milkman
  - `search={query}` - Search name/description
  - `ordering={field}` - Sort by field (price, created_at, name)
- **Response:**
```json
{
  "count": 10,
  "next": "http://localhost:8000/api/products/product/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Cow Milk",
      "category": 1,
      "price": 50.0,
      "quantity_available": 100,
      "available": true,
      "milkman": 1,
      "description": "Fresh cow milk",
      "image": "http://localhost:8000/media/products/milk.jpg",
      "created_at": "2024-01-01T10:00:00Z"
    }
  ]
}
```

### Get Product by Category
- **Endpoint:** `GET /api/products/product/by_category/?category_id=1`

### Get Product by Milkman
- **Endpoint:** `GET /api/products/product/by_milkman/?milkman_id=1`

### Create Product (Milkman only)
- **Endpoint:** `POST /api/products/product/`
- **Body:**
```json
{
  "name": "Fresh Milk",
  "category": 1,
  "price": 50.0,
  "quantity_available": 100,
  "description": "Pure cow milk",
  "image": "[file]"
}
```

### Update Product
- **Endpoint:** `PATCH /api/products/product/{id}/`
- **Body:** (any of the fields above)

### Delete Product
- **Endpoint:** `DELETE /api/products/product/{id}/`

---

## Subscriptions API (`/api/subscriptions/`)

### List Subscriptions
- **Endpoint:** `GET /api/subscriptions/`
- **Query Parameters:**
  - `status={ACTIVE|PAUSED|CANCELLED}` - Filter by status
  - `frequency={DAILY|WEEKLY|MONTHLY}` - Filter by frequency
  - `customer={customer_id}` - Filter by customer
  - `milkman={milkman_id}` - Filter by milkman
- **Response:**
```json
{
  "count": 5,
  "results": [
    {
      "id": 1,
      "product": 1,
      "product_name": "Cow Milk",
      "customer": 1,
      "customer_name": "John Doe",
      "milkman": 1,
      "start_date": "2024-01-01",
      "end_date": "2024-12-31",
      "frequency": "DAILY",
      "quantity": 1,
      "total_amount": 18250.0,
      "status": "ACTIVE",
      "created_at": "2024-01-01T10:00:00Z"
    }
  ]
}
```

### Create Subscription (Customer only)
- **Endpoint:** `POST /api/subscriptions/`
- **Body:**
```json
{
  "product": 1,
  "start_date": "2024-01-01",
  "end_date": "2024-12-31",
  "frequency": "DAILY",
  "quantity": 2
}
```
- **Note:** `total_amount` is calculated automatically based on frequency

### Get Subscription Details
- **Endpoint:** `GET /api/subscriptions/{id}/`

### Update Subscription
- **Endpoint:** `PATCH /api/subscriptions/{id}/`

### Cancel Subscription
- **Endpoint:** `POST /api/subscriptions/{id}/cancel/`
- **Response:** `{"message": "Subscription cancelled", "status": "CANCELLED"}`

### Pause Subscription
- **Endpoint:** `POST /api/subscriptions/{id}/pause/`
- **Response:** `{"message": "Subscription paused", "status": "PAUSED"}`

### Resume Subscription
- **Endpoint:** `POST /api/subscriptions/{id}/resume/`
- **Response:** `{"message": "Subscription resumed", "status": "ACTIVE"}`

### Get Active Subscriptions
- **Endpoint:** `GET /api/subscriptions/active/`

---

## Orders API (`/api/orders/`)

### List Orders
- **Endpoint:** `GET /api/orders/`
- **Query Parameters:**
  - `status={PENDING|CONFIRMED|OUT_FOR_DELIVERY|DELIVERED|CANCELLED}` - Filter by status
  - `delivery_date={YYYY-MM-DD}` - Filter by delivery date
  - `customer={customer_id}` - Filter by customer
  - `milkman={milkman_id}` - Filter by milkman
- **Response:**
```json
{
  "count": 10,
  "results": [
    {
      "id": 1,
      "subscription": 1,
      "customer": 1,
      "customer_name": "John Doe",
      "milkman": 1,
      "product": 1,
      "quantity": 2,
      "delivery_date": "2024-01-15",
      "status": "PENDING",
      "notes": "Please leave at gate",
      "created_at": "2024-01-01T10:00:00Z"
    }
  ]
}
```

### Get Order Details
- **Endpoint:** `GET /api/orders/{id}/`

### Get Pending Orders
- **Endpoint:** `GET /api/orders/pending/`

### Get Delivered Orders
- **Endpoint:** `GET /api/orders/delivered/`

### Confirm Order (Milkman only)
- **Endpoint:** `POST /api/orders/{id}/confirm/`
- **Response:**
```json
{
  "message": "Order confirmed",
  "order_id": 1,
  "status": "CONFIRMED"
}
```

### Mark for Delivery (Milkman only)
- **Endpoint:** `POST /api/orders/{id}/mark_for_delivery/`
- **Response:**
```json
{
  "message": "Order marked for delivery",
  "status": "OUT_FOR_DELIVERY"
}
```

### Mark as Delivered (Milkman only)
- **Endpoint:** `POST /api/orders/{id}/mark_delivered/`
- **Response:**
```json
{
  "message": "Order marked as delivered",
  "status": "DELIVERED"
}
```

### Cancel Order (Milkman only)
- **Endpoint:** `POST /api/orders/{id}/cancel/`
- **Response:**
```json
{
  "message": "Order cancelled",
  "status": "CANCELLED"
}
```

### Get Orders by Date
- **Endpoint:** `GET /api/orders/by_date/?date=2024-01-15`

---

## Reviews API (`/api/reviews/`)

### List Reviews
- **Endpoint:** `GET /api/reviews/`
- **Query Parameters:**
  - `product={product_id}` - Filter by product
  - `customer={customer_id}` - Filter by customer
  - `rating={1-5}` - Filter by rating
  - `search={query}` - Search review text
  - `ordering={rating|created_at}` - Sort reviews
- **Response:**
```json
{
  "count": 20,
  "results": [
    {
      "id": 1,
      "customer_name": "John Doe",
      "product_name": "Cow Milk",
      "rating": 5,
      "review_text": "Excellent quality milk!"
    }
  ]
}
```

### Create Review (Customer only)
- **Endpoint:** `POST /api/reviews/`
- **Body:**
```json
{
  "product": 1,
  "rating": 5,
  "review_text": "Great quality and fresh milk"
}
```
- **Note:** Customers can only review a product once

### Get Review Details
- **Endpoint:** `GET /api/reviews/{id}/`

### Update Review (Owner only)
- **Endpoint:** `PATCH /api/reviews/{id}/`

### Delete Review (Owner only)
- **Endpoint:** `DELETE /api/reviews/{id}/`

### Get My Reviews (Customer only)
- **Endpoint:** `GET /api/reviews/my_reviews/`

### Get Top Rated Products
- **Endpoint:** `GET /api/reviews/top_rated/?limit=10`
- **Response:**
```json
[
  {
    "id": 1,
    "name": "Cow Milk",
    "avg_rating": 4.8,
    "review_count": 25
  }
]
```

### Get Reviews by Rating
- **Endpoint:** `GET /api/reviews/by_rating/?rating=5`

### Get Product Reviews
- **Endpoint:** `GET /api/reviews/product_reviews/?product_id=1`
- **Response:**
```json
{
  "product": {
    "id": 1,
    "name": "Cow Milk",
    "avg_rating": 4.8,
    "total_reviews": 25
  },
  "reviews": [...]
}
```

---

## Status Codes

- **200 OK** - Successful GET, PATCH, POST response
- **201 Created** - Successful POST creating new resource
- **204 No Content** - Successful DELETE
- **400 Bad Request** - Invalid request data
- **403 Forbidden** - Unauthorized action
- **404 Not Found** - Resource not found
- **500 Server Error** - Internal server error

## Error Response Format

```json
{
  "error": "Error message describing what went wrong"
}
```

## Testing

Use tools like Postman or curl to test the API:

```bash
# Login
curl -X POST http://localhost:8000/api/auth/register-view/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"user","password":"pass"}'

# List products
curl -X GET http://localhost:8000/api/products/product/ \
  -H "Cookie: sessionid=..."

# Create subscription
curl -X POST http://localhost:8000/api/subscriptions/ \
  -H "Content-Type: application/json" \
  -H "Cookie: sessionid=..." \
  -d '{"product":1,"start_date":"2024-01-01","end_date":"2024-12-31","frequency":"DAILY","quantity":1}'
```

## Pagination

All list endpoints support pagination:
- **Default page size:** 10 items
- **Query parameter:** `?page=2`
- **Response includes:**
  - `count` - Total number of items
  - `next` - URL for next page
  - `previous` - URL for previous page
  - `results` - Array of items
