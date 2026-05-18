from django.db import models

# 2. Modelo de Proveedor (se enlaza a supplier_table)
class Proveedor(models.Model):
    # Mapea 'nombre' a la columna 'supplier' de la DB
    nombre = models.CharField(max_length=200, unique=True, db_column='supplier')
    # Mapea 'contacto' a la columna 'phone_number' de la DB
    contacto = models.CharField(max_length=100, blank=True, db_column='phone_number')

    class Meta:
        # Mapeo al nombre real de la tabla en PostgreSQL
        db_table = 'supplier_table'

    def __str__(self):
        return self.nombre

# 3. Modelo de Precio (se enlaza a product_list_supplier_table)
class PrecioProveedor(models.Model):
    # Mapea 'producto' a la columna de FK 'id_product'
    producto = models.CharField(
        db_column='id', primary_key=True
    )
    product_name = models.CharField(max_length=150, null=True, blank=True)
    # Mapea 'proveedor' a la columna de FK 'id_supplier'
    proveedor = models.ForeignKey(
        Proveedor, 
        on_delete=models.CASCADE,
        db_column='id_supplier'
    )
    
    # Mapea 'precio' a la columna 'price' de la DB
    price = models.FloatField()
    
    # 🛑 CAMPO fecha_actualizacion ELIMINADO (no existe en tu esquema)
    
    class Meta:
        # Mapeo al nombre real de la tabla en PostgreSQL
        db_table = 'product_list_supplier_table'
        unique_together = ('producto', 'proveedor')
        verbose_name = "Precio por Proveedor"
        verbose_name_plural = "Precios de Proveedores"

    def __str__(self):
        return f"{self.producto.nombre} - {self.proveedor.nombre}: {self.precio}"