from rest_framework import serializers
from .models import User, ProviderProfile

class ProviderProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProviderProfile
        fields = ['business_name', 'bio', 'experience_years', 'is_verified', 'available_now']
        read_only_fields = ['is_verified']


class RegisterSerializer(serializers.ModelSerializer):
    provider_profile = ProviderProfileSerializer(required=False)
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'role', 'phone', 'city', 'provider_profile']

    def create(self, validated_data):
        provider_data = validated_data.pop('provider_profile', None)
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        if user.role == 'provider' and provider_data:
            ProviderProfile.objects.create(user=user, **provider_data)
        elif user.role == 'provider':
            ProviderProfile.objects.create(user=user, business_name=f"{user.username}'s Services")
        return user


class UserSerializer(serializers.ModelSerializer):
    provider_profile = ProviderProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'phone', 'city', 'provider_profile']
