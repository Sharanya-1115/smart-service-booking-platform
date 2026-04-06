from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Booking
from .serializers import BookingSerializer, BookingStatusSerializer

class BookingListCreateView(generics.ListCreateAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'provider':
            return Booking.objects.filter(provider=user).select_related('service', 'customer', 'provider').order_by('-created_at')
        return Booking.objects.filter(customer=user).select_related('service', 'customer', 'provider').order_by('-created_at')


class BookingDetailView(generics.RetrieveAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.select_related('service', 'customer', 'provider').all()


class BookingStatusUpdateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def patch(self, request, pk):
        booking = Booking.objects.get(pk=pk)
        if request.user != booking.provider:
            return Response({'detail': 'Only provider can update booking status.'}, status=status.HTTP_403_FORBIDDEN)
        serializer = BookingStatusSerializer(booking, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(BookingSerializer(booking).data)
