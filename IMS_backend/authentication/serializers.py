# from django.contrib.auth import get_user_model
# from rest_framework import serializers
# from django.contrib.auth.password_validation import validate_password

# User = get_user_model()

# class RegisterSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True, validators=[validate_password])
#     confrim_password = serializers.CharField(write_only=True, required=True)
#     class Meta:
#         model = User
#         fields = ['full_name', 'username', 'email', 'password','confrim_password']
        

#     def validate_email(self, value):
#         value = value.lower()
#         if not value.endswith('@gmail.com'):
#             raise serializers.ValidationError("Email must be a Gmail address with (@gmail.com).")
#         if User.objects.filter(email=value).exists():
#             raise serializers.ValidationError("Email is already registered.")
#         return value
    
#     def validate(self, attrs):
#         if attrs['password'] != attrs['confrim_password']:
#             raise serializers.ValidationError({"confrim_password": "Password and Confirm Password do not match."})
#         return attrs
    
#     def create(self, validated_data):
#         validated_data.pop('confrim_password')
#         user = User.objects.create_user(
#             username=validated_data['username'],
#             email=validated_data['email'],
#             full_name=validated_data['full_name'],
#             password=validated_data['password']
#         )
#         return user

# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ['id', 'full_name', 'username', 'email','created_at']


from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
import re

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password         = serializers.CharField(write_only=True, required=True)
    confirm_password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model  = User
        fields = ['full_name', 'username', 'email', 'password', 'confirm_password']

    def validate_full_name(self, value):
        value = value.strip()
        if len(value) < 3:
            raise serializers.ValidationError("Full name must be at least 3 characters.")
        if not re.match(r'^[a-zA-Z\s]+$', value):
            raise serializers.ValidationError("Full name can only contain letters and spaces.")
        return value

    def validate_username(self, value):
        value = value.strip()
        if len(value) < 3:
            raise serializers.ValidationError("Username must be at least 3 characters.")
        if not re.match(r'^[a-zA-Z0-9_]+$', value):
            raise serializers.ValidationError("Username can only contain letters, numbers, and underscores.")
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("This username is already taken.")
        return value

    def validate_email(self, value):
        value = value.strip().lower()
        if not value.endswith('@gmail.com'):
            raise serializers.ValidationError("Only Gmail addresses (@gmail.com) are allowed.")
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("This email is already registered.")
        return value

    def validate_password(self, value):
        # Enforce strong password rules
        if len(value) < 8:
            raise serializers.ValidationError("Password must be at least 8 characters.")
        if not re.search(r'[A-Z]', value):
            raise serializers.ValidationError("Password must contain at least one uppercase letter.")
        if not re.search(r'[a-z]', value):
            raise serializers.ValidationError("Password must contain at least one lowercase letter.")
        if not re.search(r'\d', value):
            raise serializers.ValidationError("Password must contain at least one digit.")
        if not re.search(r'[!@#$%^&*(),.?\":{}|<>]', value):
            raise serializers.ValidationError("Password must contain at least one special character.")
        validate_password(value)  # Django's built-in validators as well
        return value

    def validate(self, attrs):
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})
        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        return User.objects.create_user(
            username  = validated_data['username'],
            email     = validated_data['email'],
            full_name = validated_data['full_name'],
            password  = validated_data['password'],
        )


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model  = User
        fields = ['id', 'full_name', 'username', 'email', 'created_at']


class ChangePasswordSerializer(serializers.Serializer):
    old_password     = serializers.CharField(write_only=True, required=True)
    new_password     = serializers.CharField(write_only=True, required=True)
    confirm_password = serializers.CharField(write_only=True, required=True)

    def validate_new_password(self, value):
        if len(value) < 8:
            raise serializers.ValidationError("Password must be at least 8 characters.")
        if not re.search(r'[A-Z]', value):
            raise serializers.ValidationError("Must contain at least one uppercase letter.")
        if not re.search(r'\d', value):
            raise serializers.ValidationError("Must contain at least one digit.")
        if not re.search(r'[!@#$%^&*(),.?\":{}|<>]', value):
            raise serializers.ValidationError("Must contain at least one special character.")
        validate_password(value)
        return value

    def validate(self, attrs):
        if attrs['new_password'] != attrs['confirm_password']:
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})
        return attrs


class UpdateProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model  = User
        fields = ['full_name', 'email']

    def validate_email(self, value):
        value = value.strip().lower()
        if not value.endswith('@gmail.com'):
            raise serializers.ValidationError("Only Gmail addresses are allowed.")
        # Exclude current user from uniqueness check
        if User.objects.filter(email=value).exclude(pk=self.instance.pk).exists():
            raise serializers.ValidationError("This email is already in use.")
        return value