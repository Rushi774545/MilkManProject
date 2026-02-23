# API Testing Guide

## Prerequisites
- Server running: `python manage.py runserver`
- Postman or curl installed
- Sample data created (via admin panel or fixtures)

## 1. Authentication Flow

### Create a Test Account
```bash
curl -X POST http://localhost:8000/api/auth/register-view/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "testpass123",
    "email": "test@example.com",
    "user_type": "customer",
    "first_name": "Test",
    "last_name": "User",
    "phone_number": "9876543210",
    "address": "123 Test Street"
  }'
```

### Login
```bash
curl -X POST http://localhost:8000/api/auth/register-view/login/ \
  -H "Content-Type: application/json" \
  -c cookies.txt \
  -d '{
    "username": "testuser",
    "password": "testpass123"
  }'
```

Note: Save the session cookie for subsequent requests using `-c cookies.txt` and load with `-b cookies.txt`

### Get User Profile
```bash
curl -X GET http://localhost:8000/api/auth/user-profile-view/ \
  -H "Cookie: sessionid=[your_session_id]"
```

---

## 2. Products API

### List All Categories
```bash
curl -X GET http://localhost:8000/api/products/category/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### List All Products
```bash
curl -X GET http://localhost:8000/api/products/product/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Filter Products by Category
```bash
curl -X GET "http://localhost:8000/api/products/product/?category=1" \
  -H "Cookie: sessionid=[your_session_id]"
```

### Search Products
```bash
curl -X GET "http://localhost:8000/api/products/product/?search=milk" \
  -H "Cookie: sessionid=[your_session_id]"
```

### Sort Products by Price (Ascending)
```bash
curl -X GET "http://localhost:8000/api/products/product/?ordering=price" \
  -H "Cookie: sessionid=[your_session_id]"
```

### Sort by Price (Descending)
```bash
curl -X GET "http://localhost:8000/api/products/product/?ordering=-price" \
  -H "Cookie: sessionid=[your_session_id]"
```

### Create New Product (Milkman Only)
```bash
curl -X POST http://localhost:8000/api/products/product/ \
  -H "Content-Type: application/json" \
  -H "Cookie: sessionid=[your_session_id]" \
  -d '{
    "name": "Toned Milk",
    "category": 1,
    "price": 40.0,
    "quantity_available": 150,
    "description": "Fresh toned milk",
    "available": true
  }'
```

### Get Products by Milkman
```bash
curl -X GET "http://localhost:8000/api/products/product/by_milkman/?milkman_id=1" \
  -H "Cookie: sessionid=[your_session_id]"
```

---

## 3. Subscriptions API

### List Subscriptions
```bash
curl -X GET http://localhost:8000/api/subscriptions/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Filter Active Subscriptions
```bash
curl -X GET "http://localhost:8000/api/subscriptions/?status=ACTIVE" \
  -H "Cookie: sessionid=[your_session_id]"
```

### Get Active Subscriptions (Custom Action)
```bash
curl -X GET http://localhost:8000/api/subscriptions/active/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Create Subscription (Customer Only)
```bash
curl -X POST http://localhost:8000/api/subscriptions/ \
  -H "Content-Type: application/json" \
  -H "Cookie: sessionid=[your_session_id]" \
  -d '{
    "product": 1,
    "start_date": "2024-01-01",
    "end_date": "2024-12-31",
    "frequency": "DAILY",
    "quantity": 2
  }'
```

### Get Subscription Details
```bash
curl -X GET http://localhost:8000/api/subscriptions/1/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Cancel Subscription
```bash
curl -X POST http://localhost:8000/api/subscriptions/1/cancel/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Pause Subscription
```bash
curl -X POST http://localhost:8000/api/subscriptions/1/pause/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Resume Subscription
```bash
curl -X POST http://localhost:8000/api/subscriptions/1/resume/ \
  -H "Cookie: sessionid=[your_session_id]"
```

---

## 4. Orders API

### List Orders
```bash
curl -X GET http://localhost:8000/api/orders/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Filter Orders by Status
```bash
curl -X GET "http://localhost:8000/api/orders/?status=PENDING" \
  -H "Cookie: sessionid=[your_session_id]"
```

### Get Pending Orders (Custom Action)
```bash
curl -X GET http://localhost:8000/api/orders/pending/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Get Delivered Orders
```bash
curl -X GET http://localhost:8000/api/orders/delivered/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Get Orders by Date
```bash
curl -X GET "http://localhost:8000/api/orders/by_date/?date=2024-01-15" \
  -H "Cookie: sessionid=[your_session_id]"
```

### Confirm Order (Milkman Only)
```bash
curl -X POST http://localhost:8000/api/orders/1/confirm/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Mark Order for Delivery
```bash
curl -X POST http://localhost:8000/api/orders/1/mark_for_delivery/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Mark Order as Delivered
```bash
curl -X POST http://localhost:8000/api/orders/1/mark_delivered/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Cancel Order
```bash
curl -X POST http://localhost:8000/api/orders/1/cancel/ \
  -H "Cookie: sessionid=[your_session_id]"
```

---

## 5. Reviews API

### List All Reviews
```bash
curl -X GET http://localhost:8000/api/reviews/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Filter Reviews by Product
```bash
curl -X GET "http://localhost:8000/api/reviews/?product=1" \
  -H "Cookie: sessionid=[your_session_id]"
```

### Filter Reviews by Rating
```bash
curl -X GET "http://localhost:8000/api/reviews/by_rating/?rating=5" \
  -H "Cookie: sessionid=[your_session_id]"
```

### Get Top Rated Products
```bash
curl -X GET "http://localhost:8000/api/reviews/top_rated/?limit=5" \
  -H "Cookie: sessionid=[your_session_id]"
```

### Create Review (Customer Only)
```bash
curl -X POST http://localhost:8000/api/reviews/ \
  -H "Content-Type: application/json" \
  -H "Cookie: sessionid=[your_session_id]" \
  -d '{
    "product": 1,
    "rating": 5,
    "review_text": "Excellent quality milk! Very fresh."
  }'
```

### Get My Reviews (Customer Only)
```bash
curl -X GET http://localhost:8000/api/reviews/my_reviews/ \
  -H "Cookie: sessionid=[your_session_id]"
```

### Get All Reviews for a Product
```bash
curl -X GET "http://localhost:8000/api/reviews/product_reviews/?product_id=1" \
  -H "Cookie: sessionid=[your_session_id]"
```

### Update Review (Owner Only)
```bash
curl -X PATCH http://localhost:8000/api/reviews/1/ \
  -H "Content-Type: application/json" \
  -H "Cookie: sessionid=[your_session_id]" \
  -d '{
    "rating": 4,
    "review_text": "Good quality milk"
  }'
```

### Delete Review (Owner Only)
```bash
curl -X DELETE http://localhost:8000/api/reviews/1/ \
  -H "Cookie: sessionid=[your_session_id]"
```

---

## Testing with Postman

1. **Set Environment Variable:**
   - Add variable: `session_id` = actual session ID from login response
   - Use in headers: `Cookie: sessionid={{session_id}}`

2. **Pre-Request Script for Login:**
   ```javascript
   // Save session ID from login response automatically
   var sessionId = pm.cookies.get('sessionid');
   pm.environment.set("session_id", sessionId);
   ```

3. **Import Collection:**
   - Create collection: "Milkman API"
   - Create folders: auth, products, subscriptions, orders, reviews
   - Add requests under each folder with saved environment variables

---

## Common Error Responses

### 401 Unauthorized
```json
{"detail": "Authentication credentials were not provided."}
```
**Solution:** Include valid session cookie in request

### 403 Forbidden
```json
{"error": "Only customers can create reviews"}
```
**Solution:** Check user role permissions for the action

### 400 Bad Request
```json
{"error": "You have already reviewed this product"}
```
**Solution:** Check request data validation and constraints

### 404 Not Found
```json
{"detail": "Not found."}
```
**Solution:** Verify resource ID exists

---

## Pagination Testing

### Test Pagination
```bash
curl -X GET "http://localhost:8000/api/products/product/?page=2" \
  -H "Cookie: sessionid=[your_session_id]"
```

Response includes:
- `count` - Total items
- `next` - URL for next page
- `previous` - URL for previous page
- `results` - Current page items

---

## Useful Tips

1. **Save Cookies Automatically:**
   ```bash
   curl -X POST http://localhost:8000/api/auth/register-view/login/ \
     -c cookies.txt \
     -d '{"username":"testuser","password":"testpass123"}'
   
   curl -X GET http://localhost:8000/api/products/product/ \
     -b cookies.txt
   ```

2. **Pretty Print JSON:**
   ```bash
   curl -X GET http://localhost:8000/api/products/product/ \
     -b cookies.txt | python -m json.tool
   ```

3. **Count Results:**
   ```bash
   curl -X GET http://localhost:8000/api/products/product/ \
     -b cookies.txt | python -m json.tool | grep -c '"id"'
   ```

4. **Extract Specific Fields:**
   ```bash
   curl -X GET http://localhost:8000/api/products/product/ \
     -b cookies.txt | python -c "import json,sys; [print(p['name']) for p in json.load(sys.stdin)['results']]"
   ```
