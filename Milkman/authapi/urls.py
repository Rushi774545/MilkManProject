from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RegisterViewSet, LoginViewSet, LogoutViewSet, UserProfileViewSet

router = DefaultRouter()
router.register(r'register', RegisterViewSet, basename='register')
router.register(r'login', LoginViewSet, basename='login')
router.register(r'logout', LogoutViewSet, basename='logout')
router.register(r'profile', UserProfileViewSet, basename='profile')

app_name = 'authapi'

urlpatterns = [
    path('', include(router.urls)),
]
