# ApiInventario/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, SupplierCatalogViewSet, InventoryViewSet

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'supplier-catalog', SupplierCatalogViewSet)
router.register(r'inventory', InventoryViewSet)

urlpatterns = [
    # Quitamos 'products/' para que las rutas cuelguen directo de 'api/inventario/'
    path('', include(router.urls)), 
]