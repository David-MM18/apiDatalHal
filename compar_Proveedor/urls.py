from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductoViewSet, ProveedorViewSet, PrecioProveedorViewSet

router = DefaultRouter()

# Si ProductoViewSet hereda de viewsets.ViewSet, 
# es obligatorio poner el 'basename'
router.register(r'productos', ProductoViewSet, basename='productos')

router.register(r'proveedores', ProveedorViewSet)
router.register(r'precios', PrecioProveedorViewSet)

urlpatterns = [
    path('', include(router.urls)),
]