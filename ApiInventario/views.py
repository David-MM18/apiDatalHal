from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Category, SupplierProduct, InventoryProduct
from .serializers import CategorySerializer, SupplierProductSerializer, InventoryProductSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class SupplierCatalogViewSet(viewsets.ReadOnlyModelViewSet):
    """Solo lectura para el catálogo de proveedores"""
    queryset = SupplierProduct.objects.all()
    serializer_class = SupplierProductSerializer

class InventoryViewSet(viewsets.ModelViewSet):
    """CRUD para tu inventario real"""
    queryset = InventoryProduct.objects.all()
    serializer_class = InventoryProductSerializer

    def perform_create(self, serializer):
        # Lógica automática: Si el stock es > 0, in_stock es True
        stock = self.request.data.get('stock', 0)
        in_stock = int(stock) > 0
        serializer.save(in_stock=in_stock)

    def perform_update(self, serializer):
        stock = self.request.data.get('stock', 0)
        in_stock = int(stock) > 0
        serializer.save(in_stock=in_stock)