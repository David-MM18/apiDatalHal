from rest_framework import serializers
from .models import Proveedor, PrecioProveedor

class ProveedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proveedor
        fields = ['id', 'nombre', 'contacto']

class PrecioProveedorSerializer(serializers.ModelSerializer):
    proveedor = ProveedorSerializer(read_only=True) 
    # Mapeamos 'price' (DB) a 'precio' (JSON)
    precio = serializers.FloatField(source='price')
    
    class Meta:
        model = PrecioProveedor
        fields = ['product_name', 'precio', 'proveedor']