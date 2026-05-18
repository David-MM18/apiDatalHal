from rest_framework import serializers
from .models import Category, SupplierProduct, InventoryProduct

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class SupplierProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupplierProduct
        fields = '__all__'

class InventoryProductSerializer(serializers.ModelSerializer):
    # Esto permite que al LISTAR veas el nombre de la categoría
    category_name = serializers.ReadOnlyField(source='id_category.category')
    in_stock = serializers.CharField()
    class Meta:
        model = InventoryProduct
        fields = [
            'id', 'product', 'price', 'stock', 
            'id_category', 'category_name', 'id_supplier', 
            'in_stock', 'last_supply_date'
        ]