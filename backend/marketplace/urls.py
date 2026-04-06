from django.urls import path
from .views import CategoryListView, ServiceListCreateView, ServiceDetailView

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('', ServiceListCreateView.as_view(), name='service-list-create'),
    path('<int:pk>/', ServiceDetailView.as_view(), name='service-detail'),
]
