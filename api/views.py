from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from rest_framework import status, permissions
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.db.models import Q
import uuid
from datetime import datetime

from .models import Product, BlogPost, ContactMessage, UserProfile
from .serializers import ProductSerializer, BlogPostSerializer, ContactMessageSerializer, UserProfileSerializer


# JWT Token Builder
def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }


class UserRegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        email = request.data.get('email', '').strip()
        password = request.data.get('password', '').strip()
        name = request.data.get('name', '').strip()
        phone = request.data.get('phone', '').strip()
        company = request.data.get('companyName', '').strip()

        if not email or not password or not name:
            return Response(
                {'message': 'Name, email and password are required fields.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if User.objects.filter(username=email).exists():
            return Response(
                {'message': 'A user account with this email already exists.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password,
                first_name=name
            )

            profile = user.profile
            if phone:
                profile.phone = phone
            if company:
                profile.company_name = company
            profile.save()

            tokens = get_tokens_for_user(user)

            return Response({
                'token': tokens['access'],
                'user': UserProfileSerializer(profile).data
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            print(f"Registration error: {str(e)}")
            return Response(
                {'message': f'Registration failed: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class UserLoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        email = request.data.get('email', '').strip()
        password = request.data.get('password', '').strip()

        if not email or not password:
            return Response(
                {'message': 'Please provide email and password.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = authenticate(username=email, password=password)

        if user is None:
            return Response(
                {'message': 'Invalid email or password credentials.'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        tokens = get_tokens_for_user(user)

        return Response({
            'token': tokens['access'],
            'user': UserProfileSerializer(user.profile).data
        })


class GoogleSignInView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        email = request.data.get('email', '').strip()
        name = request.data.get('name', 'Google Client').strip()

        if not email:
            return Response(
                {'message': 'Google authentication email is missing.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        user, created = User.objects.get_or_create(username=email, email=email)

        if created:
            user.first_name = name
            user.set_unusable_password()
            user.save()

        tokens = get_tokens_for_user(user)

        return Response({
            'token': tokens['access'],
            'user': UserProfileSerializer(user.profile).data
        })


class ProfileDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserProfileSerializer(request.user.profile)
        return Response(serializer.data)

    def put(self, request):
        profile = request.user.profile

        first_name = request.data.get('name', '').strip()
        if first_name:
            request.user.first_name = first_name
            request.user.save()

        profile.phone = request.data.get('phone', profile.phone).strip()
        profile.company_name = request.data.get('companyName', profile.company_name).strip()
        profile.bio = request.data.get('bio', profile.bio).strip()

        if 'bookmarks' in request.data:
            profile.bookmarks = request.data.get('bookmarks')

        profile.save()
        return Response({
            'success': True,
            'user': UserProfileSerializer(profile).data
        })


class ProductListView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        category = request.query_params.get('category', 'all')
        search_query = request.query_params.get('search', '').strip()

        queryset = Product.objects.all()

        if category != 'all':
            queryset = queryset.filter(category=category)

        if search_query:
            queryset = queryset.filter(
                Q(title_ru__icontains=search_query) |
                Q(title_en__icontains=search_query) |
                Q(title_uz__icontains=search_query) |
                Q(description_ru__icontains=search_query) |
                Q(description_en__icontains=search_query) |
                Q(description_uz__icontains=search_query)
            )

        serializer = ProductSerializer(queryset, many=True)
        return Response(serializer.data)


class ProductDetailView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request, identifier):
        try:
            prod = Product.objects.get(identifier=identifier)
            return Response(ProductSerializer(prod).data)
        except Product.DoesNotExist:
            return Response({'error': 'Product not found.'}, status=status.HTTP_404_NOT_FOUND)


class BlogListView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        category = request.query_params.get('category', 'all')
        search_query = request.query_params.get('search', '').strip()

        queryset = BlogPost.objects.all()

        if category != 'all':
            queryset = queryset.filter(category=category)

        if search_query:
            queryset = queryset.filter(
                Q(title_ru__icontains=search_query) |
                Q(title_en__icontains=search_query) |
                Q(title_uz__icontains=search_query) |
                Q(summary_ru__icontains=search_query) |
                Q(summary_en__icontains=search_query) |
                Q(summary_uz__icontains=search_query)
            )

        serializer = BlogPostSerializer(queryset, many=True)
        return Response(serializer.data)


class BlogPostDetailView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request, identifier):
        try:
            post = BlogPost.objects.get(identifier=identifier)
            return Response(BlogPostSerializer(post).data)
        except BlogPost.DoesNotExist:
            return Response({'error': 'BlogPost not found.'}, status=status.HTTP_404_NOT_FOUND)


class ContactCreateView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = ContactMessageSerializer(data=request.data)
        if serializer.is_valid():
            contact_msg = serializer.save()

            auth_header = request.headers.get('Authorization', '')
            if auth_header.startswith('Bearer '):
                try:
                    from rest_framework_simplejwt.authentication import JWTAuthentication
                    auth = JWTAuthentication()
                    validated_token = auth.get_validated_token(auth_header.split(' ')[1])
                    user = auth.get_user(validated_token)
                    if user:
                        profile = user.profile
                        inquiries_list = list(profile.inquiries)
                        inquiries_list.append({
                            'id': f"inq-{uuid.uuid4().hex[:6]}",
                            'productTitle': contact_msg.message[:40] + "...",
                            'createdAt': contact_msg.created_at.isoformat(),
                            'status': 'pending'
                        })
                        profile.inquiries = inquiries_list
                        profile.save()
                except Exception as e:
                    print("Skipped appending auth inline CRM inquiries:", e)

            return Response({'success': True, 'message': 'Contact message processed successfully.'})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileInquiryView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        product_id = request.data.get('productId', '')
        product_title = request.data.get('productTitle', '')

        if not product_id or not product_title:
            return Response(
                {'message': 'Product ID and title are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        profile = request.user.profile

        inquiries_list = list(profile.inquiries)
        for inquiry in inquiries_list:
            if inquiry.get('productId') == product_id and inquiry.get('status') == 'pending':
                return Response(
                    {'message': 'You already have an active pending review for this service.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

        new_inquiry = {
            'id': f"inq-{uuid.uuid4().hex[:8]}",
            'productId': product_id,
            'productTitle': product_title,
            'createdAt': datetime.now().isoformat(),
            'status': 'pending'
        }

        inquiries_list.append(new_inquiry)
        profile.inquiries = inquiries_list
        profile.save()

        return Response({
            'success': True,
            'user': UserProfileSerializer(profile).data
        }, status=status.HTTP_201_CREATED)