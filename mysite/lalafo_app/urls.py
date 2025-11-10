from .views import CategoryViewSet, ProductViewSet
from rest_framework import routers
from django.urls import path, include

routers = routers.DefaultRouter()
routers.register(r'category', CategoryViewSet)
routers.register(r'product', ProductViewSet)

urlpatterns = [
    path('', include(routers.urls)),
]