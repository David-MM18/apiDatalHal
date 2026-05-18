from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics
from django.db import transaction
from django.db.models import Q
import pandas as pd
import uuid

from .models import Supplier, SupplierColumnMapping, ProductListSupplier
from .serializers import SupplierSerializer
from .utils import LightAIProcessor  # Tu procesador de IA

# --- VISTAS DE PROVEEDOR (DATOS BÁSICOS) ---

class SupplierCreateView(generics.CreateAPIView):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer

class SupplierListView(generics.ListAPIView):
    serializer_class = SupplierSerializer

    def get_queryset(self):
        queryset = Supplier.objects.all()
        search_query = self.request.query_params.get('search', None)
        state_query = self.request.query_params.get('state', None)

        if search_query:
            queryset = queryset.filter(
                Q(supplier__icontains=search_query) | 
                Q(email__icontains=search_query) |
                Q(description__icontains=search_query)
            )
        if state_query is not None:
            is_active = state_query.lower() == 'true'
            queryset = queryset.filter(state=is_active)
        return queryset

# ver los detalles del proveedor y actualizar datos básicos
class SupplierDetailUpdateView(generics.RetrieveUpdateAPIView):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer

class SupplierDisableView(APIView):
    def patch(self, request, pk):
        try:
            supplier = Supplier.objects.get(pk=pk)
            
            # Buscamos el valor 'state' en el JSON enviado desde React
            # Si no se envía nada, por defecto lo desactiva (False)
            nuevo_estado = request.data.get('state', False)
            
            supplier.state = nuevo_estado
            supplier.save()
            
            accion = "Activado" if nuevo_estado else "Deshabilitado"
            return Response({"message": accion}, status=status.HTTP_200_OK)
        except Supplier.DoesNotExist:
            return Response({"error": "No encontrado"}, status=status.HTTP_404_NOT_FOUND)

# --- VISTAS DE PRODUCTOS Y ARCHIVOS ---

class ProcessPriceListView(APIView):
    """Procesa el archivo por primera vez (Paso 2 del registro)"""
    def post(self, request, supplier_id):
        file_obj = request.FILES.get('file')
        if not file_obj:
            return Response({"error": "No hay archivo"}, status=400)

        try:
            df = pd.read_csv(file_obj) if file_obj.name.endswith('.csv') else pd.read_excel(file_obj)
            df.columns = [str(c).strip() for c in df.columns]

            # Lógica de Mapeo (DB o IA)
            mappings = SupplierColumnMapping.objects.filter(proveedor_id=supplier_id)
            if mappings.exists():
                map_dict = {m.columna_sistem: m.columna_archivo for m in mappings}
            else:
                ai = LightAIProcessor()
                map_dict = ai.predict_mappings(df.columns.tolist())

            name_col = map_dict.get('product_name')
            price_col = map_dict.get('price')

            new_products = []
            with transaction.atomic():
                for _, row in df.iterrows():
                    p_name = row.get(name_col)
                    raw_price = str(row.get(price_col, 0)).replace('$', '').replace(',', '').strip()
                    try:
                        p_price = int(float(raw_price))
                    except: p_price = 0

                    if p_name:
                        new_products.append(ProductListSupplier(
                            id=str(uuid.uuid4()),
                            id_supplier=supplier_id,
                            product_name=str(p_name),
                            price=p_price
                        ))
                ProductListSupplier.objects.bulk_create(new_products)

            return Response({"message": f"Cargados {len(new_products)} productos"}, status=201)
        except Exception as e:
            return Response({"error": str(e)}, status=500)

class UpdatePriceListView(APIView):
    """Actualiza precios desde un archivo (Usado en el modal de Editar)"""
    def post(self, request, supplier_id):
        file_obj = request.FILES.get('file')
        if not file_obj:
            return Response({"error": "No hay archivo"}, status=400)

        try:
            df = pd.read_csv(file_obj) if file_obj.name.endswith('.csv') else pd.read_excel(file_obj)
            df.columns = [str(c).strip() for c in df.columns]

            mappings = SupplierColumnMapping.objects.filter(proveedor_id=supplier_id)
            map_dict = {m.columna_sistem: m.columna_archivo for m in mappings} if mappings.exists() else LightAIProcessor().predict_mappings(df.columns.tolist())

            name_col = map_dict.get('product_name')
            price_col = map_dict.get('price')

            current_products = {p.product_name: p for p in ProductListSupplier.objects.filter(id_supplier=supplier_id)}
            to_update, to_create = [], []

            with transaction.atomic():
                for _, row in df.iterrows():
                    p_name = str(row.get(name_col)).strip()
                    raw_price = str(row.get(price_col, 0)).replace('$', '').replace(',', '').strip()
                    try: p_price = float(raw_price)
                    except: p_price = 0

                    if p_name in current_products:
                        product = current_products[p_name]
                        product.price = p_price
                        to_update.append(product)
                    elif p_name and p_name != "nan":
                        to_create.append(ProductListSupplier(id=str(uuid.uuid4()), id_supplier=supplier_id, product_name=p_name, price=p_price))

                if to_update: ProductListSupplier.objects.bulk_update(to_update, ['price'])
                if to_create: ProductListSupplier.objects.bulk_create(to_create)

            return Response({"message": "Actualización exitosa", "upd": len(to_update), "new": len(to_create)}, status=200)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
        
class ProductListView(APIView):
    def get(self, request, supplier_id):
        products = ProductListSupplier.objects.filter(id_supplier=supplier_id)
        # Retornamos una lista simple de diccionarios
        data = list(products.values('id', 'product_name', 'price', 'id_category'))
        return Response(data, status=status.HTTP_200_OK)