from django.urls import path

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

from .views import ProfileView, RegisterView, AdminDashboardView, UserListView

urlpatterns = [
    path('register/',RegisterView.as_view(),name='register'),

    path('login/',TokenObtainPairView.as_view(),name='login'),

    path('refresh/',TokenRefreshView.as_view(),name='token_refresh'),
    
    path('profile/', ProfileView.as_view(), name='profile'),
    
    path('admin-dashboard/',AdminDashboardView.as_view(),name='admin-dashboard'),
    
    path('users/', UserListView.as_view(), name='user-list'),

]