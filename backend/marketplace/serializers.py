from rest_framework import serializers
from .models import Category, Service
from accounts.serializers import UserSerializer

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']


class ServiceSerializer(serializers.ModelSerializer):
    provider = UserSerializer(read_only=True)
    category_detail = CategorySerializer(source='category', read_only=True)

    class Meta:
        model = Service
        fields = ['id', 'provider', 'category', 'category_detail', 'title', 'description', 'price', 'city', 'is_active', 'created_at']

    def create(self, validated_data):
        validated_data['provider'] = self.context['request'].user
        return super().create(validated_data)
