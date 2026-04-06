from rest_framework import generics, permissions, filters
from .models import Category, Service
from .permissions import IsProvider
from .serializers import CategorySerializer, ServiceSerializer

class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all().order_by('name')
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]


class ServiceListCreateView(generics.ListCreateAPIView):
    serializer_class = ServiceSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'description', 'city', 'category__name']

    def get_queryset(self):
        queryset = Service.objects.filter(is_active=True).select_related('provider', 'category')
        category = self.request.query_params.get('category')
        city = self.request.query_params.get('city')
        if category:
            queryset = queryset.filter(category__slug=category)
        if city:
            queryset = queryset.filter(city__icontains=city)
        return queryset.order_by('-created_at')

    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated(), IsProvider()]
        return [permissions.AllowAny()]


class ServiceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Service.objects.select_related('provider', 'category').all()
    serializer_class = ServiceSerializer

    def get_permissions(self):
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            return [permissions.IsAuthenticated(), IsProvider()]
        return [permissions.AllowAny()]

    def perform_update(self, serializer):
        serializer.save(provider=self.request.user)
