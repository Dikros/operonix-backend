from django.urls import path
from .views import (
    UserRegisterView,
    UserLoginView,
    GoogleSignInView,
    ProductListView,
    ProductDetailView,
    BlogListView,
    BlogPostDetailView,
    ContactCreateView,
    ProfileDetailView,
    ProfileInquiryView,
)

urlpatterns = [
    # Auth Endpoints
    path('auth/register/', UserRegisterView.as_view(), name='auth_register'),
    path('auth/login/', UserLoginView.as_view(), name='auth_login'),
    path('auth/google/', GoogleSignInView.as_view(), name='auth_google'),

    # Profile Endpoints
    path('profile/', ProfileDetailView.as_view(), name='profile_detail'),
    path('profile/inquiry/', ProfileInquiryView.as_view(), name='profile_inquiry'),

    # Product Catalog Endpoints
    path('products/', ProductListView.as_view(), name='product_list'),
    path('products/<str:identifier>/', ProductDetailView.as_view(), name='product_detail'),

    # Blog Endpoints
    path('blog/', BlogListView.as_view(), name='blog_list'),
    path('blog/<str:identifier>/', BlogPostDetailView.as_view(), name='blog_detail'),

    # Contact form
    path('contacts/', ContactCreateView.as_view(), name='contact_create'),
]