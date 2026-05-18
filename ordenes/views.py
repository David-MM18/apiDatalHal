from django.shortcuts import render
import uuid # Para generar el sufijo único
import re # Para limpiar el nombre del producto

# Create your views here.
from rest_framework.generics import (
    ListAPIView, CreateAPIView, RetrieveAPIView,
    RetrieveUpdateDestroyAPIView # Importaciones clave para la edición
)
from rest_framework.permissions import AllowAny 
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction # Necesario para operaciones atómicas

# Importación de todos los modelos utilizados
from .models import (
    InvoiceTable, ProductsTable, ProductListSupplierTable, 
    AccountPayableDetail, AccountPayable # Asegurado que AccountPayable esté aquí
)
# Importación de todos los serializadores utilizados
from .serializers import (
    InvoiceSerializer, ProductSerializer, ProductListSupplierSerializer,
    ProductCreationSerializer, AccountPayableDetailSerializer,
    AccountPayableSerializer 
)

def generar_codigo_unico(nombre):
    # Limpiamos el nombre: solo letras y números, todo a mayúsculas
    limpio = re.sub(r'[^A-Z0-9\s]', '', nombre.upper())
    palabras = limpio.split()[:2] # Tomamos las primeras dos palabras
    base = "-".join(palabras)
    
    # Añadimos 4 caracteres aleatorios para evitar duplicados
    sufijo = str(uuid.uuid4())[:4].upper()
    return f"{base}-{sufijo}"

# ==========================================================
# VISTAS DE LECTURA (GET) - Inventario principal
# ==========================================================
class ProductListView(ListAPIView):
    """
    Vista que lista todos los productos del inventario principal (products_table).
    (GET /lista/productos/lista/)
    """
    queryset = ProductsTable.objects.all().select_related('id_category') 
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

class ProductDetailAPIView(RetrieveAPIView):
    """
    Vista que recupera un solo producto por su ID. (GET /lista/productos/<id>/)
    """
    queryset = ProductsTable.objects.all().select_related('id_category')
    serializer_class = ProductSerializer
    lookup_field = 'id'


# ==========================================================
# 1. VISTA DE CREACIÓN - Catálogo del Proveedor
# ==========================================================
class ProductListSupplierCreateView(CreateAPIView):
    """Crea un nuevo registro en el catálogo del proveedor (product_list_supplier_table)."""
    queryset = ProductListSupplierTable.objects.all()
    serializer_class = ProductListSupplierSerializer
    permission_classes = [AllowAny]
    
    

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            self.perform_create(serializer)
            headers = self.get_success_headers(serializer.data)
            return Response(
                {"message": "Registro de producto de proveedor creado exitosamente.", "data": serializer.data}, 
                status=status.HTTP_201_CREATED, 
                headers=headers
            )
            
        except Exception as e:
            return Response(
                {"error": f"Error al crear el registro: {str(e)}"}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

# ==========================================================
# 2. VISTA DE CREACIÓN - Catalogación al Inventario Principal
# ==========================================================
class ProductCreateView(CreateAPIView): 
    """
    Crea un nuevo producto en la tabla 'products_table' y calcula el stock.
    """
    queryset = ProductsTable.objects.all()
    serializer_class = ProductCreationSerializer
    permission_classes = [AllowAny]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            self.perform_create(serializer)
            
            headers = self.get_success_headers(serializer.data)
            return Response(
                {"message": "Producto catalogado exitosamente en el inventario.", "data": serializer.data}, 
                status=status.HTTP_201_CREATED, 
                headers=headers
            )
        except Exception as e:
            return Response(
                {"error": f"Error en la catalogación: {str(e)}"}, 
                status=status.HTTP_400_BAD_REQUEST 
            )


# ----------------------------------------------------------------------
# VISTAS DE COMPRAS
# ----------------------------------------------------------------------

# VISTA 1: Crear el Encabezado de la Factura (AccountPayable) (POST /lista/compras/crear/)
class AccountPayableCreateView(CreateAPIView):
    """
    Crea el registro principal de la transacción de compra (Encabezado/Factura).
    """
    queryset = AccountPayable.objects.all()
    serializer_class = AccountPayableSerializer
    permission_classes = [AllowAny]

# VISTA 1.1: OBTENER/EDITAR/ELIMINAR el ENCABEZADO por su ID
class AccountPayableRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    """
    Permite obtener (GET), actualizar (PUT/PATCH) o eliminar (DELETE)
    una factura de compra (Encabezado) por su ID.
    """
    queryset = AccountPayable.objects.all()
    serializer_class = AccountPayableSerializer
    lookup_field = 'pk' 


# VISTA 2: Registrar los Detalles de la Compra (AccountPayableDetail) (POST /lista/compras/registrar/)
class AccountPayableDetailCreateView(CreateAPIView):
    """
    Registra los detalles de la compra. 
    ADEMÁS: Por cada detalle, crea automáticamente un registro en ProductsTable.
    """
    queryset = AccountPayableDetail.objects.all()
    serializer_class = AccountPayableDetailSerializer
    permission_classes = [AllowAny]
    
    def get_serializer(self, *args, **kwargs):
        if isinstance(self.request.data, list):
            kwargs['many'] = True
        return super().get_serializer(*args, **kwargs)
    
    def create(self, request, *args, **kwargs):
        is_many = isinstance(request.data, list)
        data = request.data if is_many else [request.data]
        
        serializer = self.get_serializer(data=data, many=True)
        serializer.is_valid(raise_exception=True)
        
        try:
            with transaction.atomic():
                # 1. Guardamos los detalles de la compra
                detalles_creados = serializer.save()
                
                # 2. Lógica de creación en ProductsTable
                for detalle in detalles_creados:
                    item_catalogo = ProductListSupplierTable.objects.filter(id=detalle.id_product).first()
    
                    if item_catalogo:
                        nombre_producto = getattr(item_catalogo, 'product_name', "PRODUCTO")
                        
                        # LLAMADA CORREGIDA (sin self.)
                        nuevo_id_inventario = generar_codigo_unico(nombre_producto)

                        # 1. Creamos el producto en la tabla maestra (products_table)
                        ProductsTable.objects.create(
                            id=nuevo_id_inventario, 
                            product=nombre_producto,
                            price=detalle.amount / detalle.quantity if detalle.quantity > 0 else 0,
                            stock=int(detalle.quantity),
                            id_category=getattr(item_catalogo, 'id_category', None),
                            # CAMBIO AQUÍ: Ahora guardamos el string "Pendiente"
                            in_stock="Pendiente" 
                        )

                        # 2. SINCRONIZACIÓN: Actualizamos el detalle que se acaba de guardar
                        # Esto cambia el UUID por el nuevo código legible (ej: ARROZ-BLANCO-A1B2)
                        AccountPayableDetail.objects.filter(id=detalle.id).update(id_product=nuevo_id_inventario)

            return Response(
                {"message": "Detalles registrados y productos creados en inventario.", "data": serializer.data}, 
                status=status.HTTP_201_CREATED
            )
            
        except Exception as e:
            return Response(
                {"error": f"Error al procesar la compra e inventario: {str(e)}"}, 
                status=status.HTTP_400_BAD_REQUEST
            )


# VISTA 2.1: OBTENER/EDITAR/ELIMINAR un DETALLE de compra por su ID
class AccountPayableDetailRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    """
    Permite obtener (GET), actualizar (PUT/PATCH) o eliminar (DELETE)
    un detalle de producto de una compra por su ID.
    
    MAPEADO A: path('compras/detalle/<int:pk>/', ...)
    """
    # El queryset define qué objetos podemos operar.
    queryset = AccountPayableDetail.objects.all()
    
    # El serializador define la estructura de los datos.
    serializer_class = AccountPayableDetailSerializer
    
    # Indica que el ID a buscar en la URL es el ID primario (pk) del detalle.
    lookup_field = 'pk'
    permission_classes = [AllowAny]
    
class InvoiceCreateView(CreateAPIView):
    """ Crea la factura, descuenta stock y registra el pago """
    queryset = InvoiceTable.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = [AllowAny]

class InvoiceDetailView(RetrieveUpdateDestroyAPIView):
    """ Permite ver, editar o anular una factura específica """
    queryset = InvoiceTable.objects.all()
    serializer_class = InvoiceSerializer
    lookup_field = 'pk'
    
class InvoiceListView(ListAPIView):
    """ Retorna el historial completo de facturas """
    queryset = InvoiceTable.objects.all().order_by('-date_create')
    serializer_class = InvoiceSerializer
    permission_classes = [AllowAny]

# 2. FILTRADO: Solo facturas pendientes (is_payed = False)
class InvoicesPendingView(ListAPIView):
    """ Retorna solo las facturas que no han sido pagadas """
    serializer_class = InvoiceSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        # Filtramos directamente en la base de datos
        return InvoiceTable.objects.filter(is_payed=False).order_by('-date_create')

# 3. EDITAR FACTURA: Para cambiar el estado de pago de False a True
class InvoiceUpdateView(RetrieveUpdateDestroyAPIView):
    """ Permite ver detalle, editar o eliminar una factura específica """
    queryset = InvoiceTable.objects.all()
    serializer_class = InvoiceSerializer
    lookup_field = 'pk'