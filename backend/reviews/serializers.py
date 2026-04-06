from rest_framework import serializers
from .models import Review

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'booking', 'service', 'provider', 'customer', 'rating', 'comment', 'created_at']
        read_only_fields = ['service', 'provider', 'customer']

    def create(self, validated_data):
        booking = validated_data['booking']
        validated_data['service'] = booking.service
        validated_data['provider'] = booking.provider
        validated_data['customer'] = self.context['request'].user
        return super().create(validated_data)
