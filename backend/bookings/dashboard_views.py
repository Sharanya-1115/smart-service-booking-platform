from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Booking
from marketplace.models import Service
from reviews.models import Review

class DashboardSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        if user.role == 'provider':
            total_services = Service.objects.filter(provider=user).count()
            total_bookings = Booking.objects.filter(provider=user).count()
            completed = Booking.objects.filter(provider=user, status='completed').count()
            pending = Booking.objects.filter(provider=user, status='pending').count()
            avg_rating = Review.objects.filter(provider=user).values_list('rating', flat=True)
        else:
            total_services = 0
            total_bookings = Booking.objects.filter(customer=user).count()
            completed = Booking.objects.filter(customer=user, status='completed').count()
            pending = Booking.objects.filter(customer=user, status='pending').count()
            avg_rating = []
        avg = round(sum(avg_rating) / len(avg_rating), 1) if avg_rating else 0
        return Response({
            'role': user.role,
            'total_services': total_services,
            'total_bookings': total_bookings,
            'completed_bookings': completed,
            'pending_bookings': pending,
            'average_rating': avg,
        })
