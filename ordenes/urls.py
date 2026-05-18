from django.urls import path
from .views import (
    # Productos e Inventario
    ProductListView, 
    ProductDetailAPIView, 
    ProductCreateView,
    ProductListSupplierCreateView,
    
    # Compras (Proveedores)
    AccountPayableCreateView, 
    AccountPayableDetailCreateView,
    AccountPayableRetrieveUpdateDestroyView,
    AccountPayableDetailRetrieveUpdateDestroyView,
    
    # Ventas (Clientes) - NUEVAS FUNCIONES
    InvoiceCreateView,
    InvoiceListView,
    InvoicesPendingView,
    InvoiceUpdateView
)

urlpatterns = [
    # ==========================================================
    # RUTAS PARA PRODUCTOS E INVENTARIO
    # ==========================================================
    path('productos/lista/', ProductListView.as_view(), name='product-list'),
    path('productos/<str:id>/', ProductDetailAPIView.as_view(), name='product-detail'),
    path('productos/catalogar/', ProductCreateView.as_view(), name='product-catalog-create'),
    path('productos/crear/', ProductListSupplierCreateView.as_view(), name='product-supplier-create'),
    
    # ==========================================================
    # RUTAS PARA COMPRAS (CUENTAS POR PAGAR / PROVEEDORES)
    # ==========================================================
    path('compras/crear/', AccountPayableCreateView.as_view(), name='account-payable-create'), 
    path('compras/registrar/', AccountPayableDetailCreateView.as_view(), name='account-payable-detail-create'),
    path('compras/<int:pk>/', AccountPayableRetrieveUpdateDestroyView.as_view(), name='compra-editar'),
    path('compras/detalle/<int:pk>/', AccountPayableDetailRetrieveUpdateDestroyView.as_view(), name='compra-detalle-editar'),

    # ==========================================================
    # RUTAS PARA VENTAS (FACTURACIÓN DE CLIENTES - INVOICES)
    # ==========================================================
    # 1. Crear una nueva factura y descontar stock
    path('invoices/crear/', InvoiceCreateView.as_view(), name='invoice-create'),
    
    # 2. Ver historial completo de facturas (Pagadas y Pendientes)
    path('invoices/historial/', InvoiceListView.as_view(), name='invoice-list'),
    
    # 3. Ver solo las facturas que no han sido pagadas
    path('invoices/pendientes/', InvoicesPendingView.as_view(), name='invoice-pending'),
    
    # 4. Ver detalle, editar (ej. cambiar a pagado) o borrar una factura
    path('invoices/gestion/<int:pk>/', InvoiceUpdateView.as_view(), name='invoice-edit'),
]