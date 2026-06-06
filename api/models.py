from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('erp', 'ERP System'),
        ('crm', 'CRM System'),
        ('hr', 'HR System'),
        ('accounting', 'Accounting'),
        ('warehouse', 'Warehouse & Inventory'),
        ('telegram-bot', 'Telegram Bot'),
        ('website', 'Website'),
        ('mobile-app', 'Mobile Application'),
        ('other', 'Other'),
    ]

    identifier = models.CharField(max_length=100, unique=True, help_text="Slug ID on frontend e.g. erp-system")
    image_url = models.CharField(max_length=255, help_text="Unsplash visual image address")

    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='other')
    tags = models.JSONField(default=list, help_text="Array of string tags e.g. ['ERP', 'Finance']")

    price_min = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)
    price_max = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)

    title_ru = models.CharField(max_length=200)
    title_uz = models.CharField(max_length=200)
    title_en = models.CharField(max_length=200)

    description_ru = models.CharField(max_length=500)
    description_uz = models.CharField(max_length=500)
    description_en = models.CharField(max_length=500)

    detailed_description_ru = models.TextField()
    detailed_description_uz = models.TextField()
    detailed_description_en = models.TextField()

    price_formatted_ru = models.CharField(max_length=100)
    price_formatted_uz = models.CharField(max_length=100)
    price_formatted_en = models.CharField(max_length=100)

    features_ru = models.JSONField(default=list)
    features_uz = models.JSONField(default=list)
    features_en = models.JSONField(default=list)

    def __str__(self):
        return f"{self.title_ru} ({self.category})"


class BlogPost(models.Model):
    CATEGORY_CHOICES = [
        ('it-trends', 'IT Trends'),
        ('tutorials', 'Tutorials / Guides'),
        ('case-studies', 'Case Studies'),
        ('operonix-news', 'Operonix News'),
    ]

    identifier = models.CharField(max_length=100, unique=True)
    image_url = models.CharField(max_length=255)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='it-trends')
    author = models.CharField(max_length=100, default="Operonix Architects")
    date = models.DateField(auto_now_add=True)
    tags = models.JSONField(default=list)

    title_ru = models.CharField(max_length=250)
    title_uz = models.CharField(max_length=250)
    title_en = models.CharField(max_length=250)

    summary_ru = models.CharField(max_length=500)
    summary_uz = models.CharField(max_length=500)
    summary_en = models.CharField(max_length=500)

    content_ru = models.TextField()
    content_uz = models.TextField()
    content_en = models.TextField()

    def __str__(self):
        return self.title_ru


class ContactMessage(models.Model):
    STATUS_CHOICES = [
        ('new', 'New Request'),
        ('read', 'In Review'),
        ('answered', 'Completed'),
    ]

    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=50)
    company = models.CharField(max_length=150, blank=True)
    message = models.TextField()
    service_id = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')

    def __str__(self):
        return f"Inquiry from {self.name} ({self.company})"


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=50, blank=True)
    company_name = models.CharField(max_length=150, blank=True)
    bio = models.TextField(blank=True)

    bookmarks = models.JSONField(default=list, blank=True)
    inquiries = models.JSONField(default=list, blank=True)

    def __str__(self):
        return f"Profile for {self.user.username}"


# Signals to create UserProfile automatically
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()