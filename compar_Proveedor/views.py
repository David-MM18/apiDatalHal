from rest_framework import viewsets
from rest_framework.response import Response
from django.db.models import Count
# Asegúrate de incluir TODOS estos en la importación:
from .models import PrecioProveedor, Proveedor
from .serializers import ( 
    ProveedorSerializer, 
    PrecioProveedorSerializer
)

class ProductoViewSet(viewsets.ViewSet):
    def list(self, request):
        # 1. Obtenemos los IDs de proveedores de la URL
        proveedores_str = request.query_params.get('proveedores', '')
        ids_prov = [id.strip() for id in proveedores_str.split(',') if id.strip().isdigit()]

        if len(ids_prov) < 2:
            return Response({"error": "Selecciona al menos 2 proveedores para comparar"}, status=400)

        # 2. Buscamos nombres de productos que aparezcan en TODOS los proveedores seleccionados
        nombres_comunes = (
            PrecioProveedor.objects.filter(proveedor_id__in=ids_prov)
            .values('product_name')
            .annotate(total=Count('proveedor_id', distinct=True))
            .filter(total=len(ids_prov))
            .values_list('product_name', flat=True)
        )

        # 3. Obtenemos todos los precios de esos productos para esos proveedores
        precios_queryset = PrecioProveedor.objects.filter(
            product_name__in=nombres_comunes,
            proveedor_id__in=ids_prov
        ).select_related('proveedor')

        # 4. Agrupamos los datos para React
        # Queremos un formato: { "Producto A": [ {precio: 10, prov: X}, {precio: 12, prov: Y} ] }
        comparacion = {}
        for p in precios_queryset:
            nombre = p.product_name
            if nombre not in comparacion:
                comparacion[nombre] = {
                    "producto": nombre,
                    "precios": [],
                    "mejor_precio": None
                }
            
            datos_precio = {
                "proveedor": p.proveedor.nombre,
                "precio": p.price,
                "id_proveedor": p.proveedor_id
            }
            comparacion[nombre]["precios"].append(datos_precio)

        # 5. Calculamos el mejor precio para cada grupo
        for nombre in comparacion:
            lista_precios = [item["precio"] for item in comparacion[nombre]["precios"]]
            comparacion[nombre]["mejor_precio"] = min(lista_precios)

        return Response(list(comparacion.values()))
# Mantengo tus otras clases
class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSerializer 

class PrecioProveedorViewSet(viewsets.ModelViewSet):
    queryset = PrecioProveedor.objects.all()
    serializer_class = PrecioProveedorSerializer