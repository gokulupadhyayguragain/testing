from django.urls import path
from .views import(

 RegisterView, LoginView, LogoutView, 
 ProfileView, ChangePasswordView, DashboardView,
 SettingsView, AdminUserListView, AdminUserDetailView
 )
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    # for public
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Protected--only authenticated user
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('change-password/', ChangePasswordView.as_view(), name='change_password'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('settings/',   SettingsView.as_view(), name='settings'),

    # For Admins only
    path('admin/users/', AdminUserListView.as_view(), name='admin_users'),
    path('admin/users/<int:user_id>/', AdminUserDetailView.as_view(), name='admin_user_detail'),


]