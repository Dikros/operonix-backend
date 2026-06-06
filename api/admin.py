from django.contrib import admin
from .models import Product, BlogPost, ContactMessage, UserProfile


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('identifier', 'category', 'price_min', 'price_max')
    list_filter = ('category',)
    search_fields = ('title_ru', 'title_en', 'description_ru')


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('identifier', 'category', 'author', 'date')
    list_filter = ('category', 'date')
    search_fields = ('title_ru', 'summary_ru')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'company', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'company', 'message')


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'company_name')
    search_fields = ('user__username', 'company_name')