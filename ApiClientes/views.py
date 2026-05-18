from rest_framework import viewsets, filters # Importamos filters
from rest_framework.permissions import AllowAny
from .models import ClientTable, ClientTypeTable
from .serializers import ClientSerializer, ClientTypeSerializer

class ClientTypeViewSet(viewsets.ModelViewSet):
    queryset = ClientTypeTable.objects.all()
    serializer_class = ClientTypeSerializer
    permission_classes = [AllowAny] 

class ClientViewSet(viewsets.ModelViewSet):
    queryset = ClientTable.objects.all()
    serializer_class = ClientSerializer
    permission_classes = [AllowAny]
    
    # ACTIVAR EL MOTOR DE BÚSQUEDA
    filter_backends = [filters.SearchFilter]
    
    # Configuración de campos:
    # '^id' -> Busca que el ID empiece por la secuencia (más preciso para cédulas)
    # 'name' -> Busca que el nombre contenga la secuencia
    search_fields = ['^id', 'name'] 

    def get_queryset(self):
         queryset = ClientTable.objects.all()
         type_id = self.request.query_params.get('type_id')
         if type_id is not None:
             queryset = queryset.filter(id_client_type=type_id)
         return queryset