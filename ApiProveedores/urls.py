from django.urls import path
from .views import (
    SupplierCreateView, 
    ProcessPriceListView, 
    ProductListView,
    SupplierListView,
    SupplierDetailUpdateView, # La nueva
    UpdatePriceListView,      # La de actualización de archivo
    SupplierDisableView
)

urlpatterns = [
    # --- PROVEEDORES ---
    # GET: Listar / POST: Crear
    path('suppliers/list/', SupplierListView.as_view(), name='supplier-list'),
    path('suppliers/', SupplierCreateView.as_view(), name='supplier-create'),
    
    # GET: Ver uno / PATCH: Actualizar datos básicos (RESUELVE EL 404)
    path('suppliers/<int:pk>/', SupplierDetailUpdateView.as_view(), name='supplier-detail-update'),
    
    # PATCH: Deshabilitar
    path('suppliers/<int:pk>/disable/', SupplierDisableView.as_view(), name='supplier-disable'),

    # --- PRODUCTOS Y PRECIOS ---
    # POST: Subida inicial de precios
    path('suppliers/<int:supplier_id>/upload-prices/', ProcessPriceListView.as_view(), name='upload-prices'),
    
    # POST: Actualización de precios (desde el modal de edición)
    path('suppliers/<int:supplier_id>/update-prices/', UpdatePriceListView.as_view(), name='update-prices'),
    
    # GET: Ver productos de un proveedor
    path('suppliers/<int:supplier_id>/products/', ProductListView.as_view(), name='product-list'),
]