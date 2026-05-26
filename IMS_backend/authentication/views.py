
# Second Login Code
# from rest_framework_simplejwt.tokens import RefreshToken
# from rest_framework_simplejwt.exceptions import TokenError, InvalidToken
# from .serializers import RegisterSerializer, UserSerializer
# from rest_framework import status
# from rest_framework.response import Response
# from rest_framework.views import APIView
# from rest_framework.permissions import IsAuthenticated, AllowAny
# from django.contrib.auth import get_user_model

# User = get_user_model()

# def get_tokens_for_user(user):
#     refresh = RefreshToken.for_user(user)
#     return {
#         'refresh': str(refresh),
#         'access': str(refresh.access_token),
#     }

# class RegisterView(APIView):
#     permission_classes = [AllowAny]

#     def post(self, request):
#         serializer = RegisterSerializer(data=request.data)
#         if serializer.is_valid():
#             user = serializer.save()
#             tokens = get_tokens_for_user(user)
#             return Response({
#                 'message': 'User registered successfully',
#                 'user': UserSerializer(user).data,
#                 'tokens': tokens
#             }, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class LoginView(APIView):
#     permission_classes = [AllowAny]

#     def post(self, request):
#         identifier = request.data.get('identifier','').strip()        
#         password = request.data.get('password','').strip()

#         if not identifier or not password:
#             return Response(
#                 {'error': 'Both identifier(username / email) and password are required.'}, 
#                 status=status.HTTP_400_BAD_REQUEST
#                 )
#         if '@' in identifier:
#             try:
#                 user = User.objects.get(email=identifier.lower())
#             except User.DoesNotExist:
#                 return Response(
#                     {'error': 'No account found with this email.'},
#                     status=status.HTTP_401_UNAUTHORIZED
#                     )
#         else:
#             try:
#                 user = User.objects.get(username=identifier)
#             except User.DoesNotExist:
#                 return Response(
#                     {'error': 'No account found with this username.'},
#                     status=status.HTTP_401_UNAUTHORIZED
#                     )
            
#         if not user.check_password(password):
#             return Response(
#                 {'error': 'Incorrect password.'},
#                 status=status.HTTP_401_UNAUTHORIZED
#                 )
#         if not user.is_active:
#             return Response(
#                 {'error': 'This account is disabled. Please contact support.'},
#                 status=status.HTTP_403_FORBIDDEN
#                 )
#         tokens = get_tokens_for_user(user)
#         return Response({
#             'message': 'Login successful',
#             'user': UserSerializer(user).data,
#             'tokens': tokens
#         }, status=status.HTTP_200_OK)

# class LogoutView(APIView):
#     permission_classes = [IsAuthenticated]

#     def post(self, request):
            
#             refresh_token = request.data.get('refresh')
#             if not refresh_token:
#                 return Response(
#                     {'error': 'Refresh token is required.'}, 
#                     status=status.HTTP_400_BAD_REQUEST
#                     )
#             try:
#                 token = RefreshToken(refresh_token)
#                 token.blacklist()
#                 return Response(
#                     {'message': 'Logout successful'}, 
#                                 status=status.HTTP_205_RESET_CONTENT
#                                 )
#             except TokenError as e:
#                 return Response(
#                     {'error': 'str(e)'}, 
#                     status=status.HTTP_400_BAD_REQUEST
#                     )
# class ProfileView(APIView):
#     """"Protected route -- requires Bearer token"""
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         return Response({
#             'message': 'Authenticated.',
#             'user': UserSerializer(request.user).data,},
#             status=status.HTTP_200_OK
#         )
        
# First Login code
# # 🔹 Register
# @api_view(['POST'])
# def register(request):
#     serializer = RegisterSerializer(data=request.data)

#     if serializer.is_valid():
#         serializer.save()
#         return Response({'message': 'User registered successfully'})

#     return Response(serializer.errors)
# # 🔹 Login
# @api_view(['POST'])
# def login(request):
#     username = request.data.get('username')
#     password = request.data.get('password')
#     email= request.data.get('email')

#     user = authenticate(username=username, password=password, email=email)

#     if user is not None:
#         refresh = RefreshToken.for_user(user)

#         return Response({
#             'access': str(refresh.access_token),
#             'refresh': str(refresh)
#         })

#     return Response({'error': 'Invalid username or password'})
# # 🔹 Logout
# @api_view(['POST'])
# def logout(request):
#     return Response({
#         'message': 'Logout successful (delete token on client side)'
#     })

# Third Login code
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny

from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError

from .serializers import (
    RegisterSerializer, UserSerializer,
    ChangePasswordSerializer, UpdateProfileSerializer
)
from .permissions import IsAuthenticatedAndActive, IsAdminUser, IsOwnerOrAdmin
from .throttles import LoginRateThrottle, RegisterRateThrottle, UserBurstRateThrottle

User = get_user_model()


def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access':  str(refresh.access_token),
    }


# ──────────────────────────────────────────────
# PUBLIC ROUTES
# ──────────────────────────────────────────────

class RegisterView(APIView):
    permission_classes = [AllowAny]
    throttle_classes   = [RegisterRateThrottle]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user   = serializer.save()
            tokens = get_tokens_for_user(user)
            return Response({
                "message": "Registration successful.",
                "user":    UserSerializer(user).data,
                "tokens":  tokens,
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    permission_classes = [AllowAny]
    throttle_classes   = [LoginRateThrottle]

    def post(self, request):
        identifier = request.data.get('identifier', '').strip()
        password   = request.data.get('password', '').strip()

        if not identifier or not password:
            return Response(
                {"error": "Both identifier (username/email) and password are required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Detect email vs username
        if '@' in identifier:
            try:
                user = User.objects.get(email=identifier.lower())
            except User.DoesNotExist:
                return Response({"error": "No account found with this email."}, status=status.HTTP_404_NOT_FOUND)
        else:
            try:
                user = User.objects.get(username=identifier)
            except User.DoesNotExist:
                return Response({"error": "No account found with this username."}, status=status.HTTP_404_NOT_FOUND)

        if not user.check_password(password):
            return Response({"error": "Incorrect password."}, status=status.HTTP_401_UNAUTHORIZED)

        if not user.is_active:
            return Response({"error": "This account is disabled."}, status=status.HTTP_403_FORBIDDEN)

        tokens = get_tokens_for_user(user)
        return Response({
            "message": "Login successful.",
            "user":    UserSerializer(user).data,
            "tokens":  tokens,
        }, status=status.HTTP_200_OK)


# ──────────────────────────────────────────────
# PROTECTED ROUTES (require valid JWT)
# ──────────────────────────────────────────────

class LogoutView(APIView):
    permission_classes = [IsAuthenticatedAndActive]

    def post(self, request):
        refresh_token = request.data.get('refresh')
        if not refresh_token:
            return Response({"error": "Refresh token is required."}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"message": "Logged out successfully."}, status=status.HTTP_205_RESET_CONTENT)
        except TokenError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


class ProfileView(APIView):
    permission_classes = [IsAuthenticatedAndActive, IsOwnerOrAdmin]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response({"user": serializer.data}, status=status.HTTP_200_OK)

    def put(self, request):
        serializer = UpdateProfileSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Profile updated successfully.",
                "user":    UserSerializer(request.user).data,
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticatedAndActive]

    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        if serializer.is_valid():
            user = request.user
            if not user.check_password(serializer.validated_data['old_password']):
                return Response({"error": "Old password is incorrect."}, status=status.HTTP_400_BAD_REQUEST)
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            return Response({"message": "Password changed successfully."}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DashboardView(APIView):
    permission_classes = [IsAuthenticatedAndActive]
    throttle_classes   = [UserBurstRateThrottle]

    def get(self, request):
        return Response({
            "message": f"Welcome to your dashboard, {request.user.full_name}!",
            "user":    UserSerializer(request.user).data,
        }, status=status.HTTP_200_OK)


class SettingsView(APIView):
    permission_classes = [IsAuthenticatedAndActive]

    def get(self, request):
        return Response({
            "message":  "User settings.",
            "username": request.user.username,
            "email":    request.user.email,
        }, status=status.HTTP_200_OK)


# ──────────────────────────────────────────────
# ADMIN ONLY ROUTES
# ──────────────────────────────────────────────

class AdminUserListView(APIView):
    permission_classes = [IsAuthenticatedAndActive, IsAdminUser]

    def get(self, request):
        users = User.objects.all().order_by('-created_at')
        serializer = UserSerializer(users, many=True)
        return Response({
            "total_users": users.count(),
            "users":       serializer.data,
        }, status=status.HTTP_200_OK)


class AdminUserDetailView(APIView):
    permission_classes = [IsAuthenticatedAndActive, IsAdminUser]

    def get(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({"error": "User not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response({"user": UserSerializer(user).data}, status=status.HTTP_200_OK)

    def delete(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({"error": "User not found."}, status=status.HTTP_404_NOT_FOUND)
        user.delete()
        return Response({"message": "User deleted successfully."}, status=status.HTTP_204_NO_CONTENT)