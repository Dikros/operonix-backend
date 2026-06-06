from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Product, BlogPost, ContactMessage, UserProfile


class ProductSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()
    detailedDescription = serializers.SerializerMethodField()
    priceFormatted = serializers.SerializerMethodField()
    features = serializers.SerializerMethodField()
    id = serializers.CharField(source='identifier')

    class Meta:
        model = Product
        fields = [
            'id', 'category', 'imageUrl', 'tags', 'priceMin', 'priceMax',
            'title', 'description', 'detailedDescription', 'priceFormatted', 'features'
        ]

    imageUrl = serializers.CharField(source='image_url')
    priceMin = serializers.DecimalField(source='price_min', max_digits=12, decimal_places=2)
    priceMax = serializers.DecimalField(source='price_max', max_digits=12, decimal_places=2)

    def get_title(self, obj):
        return {'ru': obj.title_ru, 'uz': obj.title_uz, 'en': obj.title_en}

    def get_description(self, obj):
        return {'ru': obj.description_ru, 'uz': obj.description_uz, 'en': obj.description_en}

    def get_detailedDescription(self, obj):
        return {'ru': obj.detailed_description_ru, 'uz': obj.detailed_description_uz, 'en': obj.detailed_description_en}

    def get_priceFormatted(self, obj):
        return {'ru': obj.price_formatted_ru, 'uz': obj.price_formatted_uz, 'en': obj.price_formatted_en}

    def get_features(self, obj):
        return {'ru': obj.features_ru, 'uz': obj.features_uz, 'en': obj.features_en}


class BlogPostSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    summary = serializers.SerializerMethodField()
    content = serializers.SerializerMethodField()
    id = serializers.CharField(source='identifier')
    imageUrl = serializers.CharField(source='image_url')

    class Meta:
        model = BlogPost
        fields = ['id', 'category', 'imageUrl', 'author', 'date', 'tags', 'title', 'summary', 'content']

    def get_title(self, obj):
        return {'ru': obj.title_ru, 'uz': obj.title_uz, 'en': obj.title_en}

    def get_summary(self, obj):
        return {'ru': obj.summary_ru, 'uz': obj.summary_uz, 'en': obj.summary_en}

    def get_content(self, obj):
        return {'ru': obj.content_ru, 'uz': obj.content_uz, 'en': obj.content_en}


class ContactMessageSerializer(serializers.ModelSerializer):
    createdAt = serializers.DateTimeField(source='created_at', read_only=True)
    serviceId = serializers.CharField(source='service_id', required=False, allow_blank=True)

    class Meta:
        model = ContactMessage
        fields = ['id', 'name', 'email', 'phone', 'company', 'message', 'serviceId', 'createdAt', 'status']


class UserProfileSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source='user.email')
    name = serializers.CharField(source='user.first_name')
    companyName = serializers.CharField(source='company_name')

    class Meta:
        model = UserProfile
        fields = ['id', 'name', 'email', 'phone', 'companyName', 'bio', 'bookmarks', 'inquiries']
        read_only_fields = ['id', 'email']