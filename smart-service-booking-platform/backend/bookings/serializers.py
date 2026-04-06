from rest_framework import serializers
from .models import Booking
from marketplace.serializers import ServiceSerializer
from accounts.serializers import UserSerializer

class BookingSerializer(serializers.ModelSerializer):
    service_detail = ServiceSerializer(source='service', read_only=True)
    customer_detail = UserSerializer(source='customer', read_only=True)
    provider_detail = UserSerializer(source='provider', read_only=True)

    class Meta:
        model = Booking
        fields = [
            'id', 'customer', 'provider', 'service', 'service_detail', 'customer_detail', 'provider_detail',
            'booking_date', 'booking_time', 'address', 'notes', 'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['customer', 'provider', 'status']

    def create(self, validated_data):
        service = validated_data['service']
        validated_data['customer'] = self.context['request'].user
        validated_data['provider'] = service.provider
        return super().create(validated_data)


class BookingStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['status']
