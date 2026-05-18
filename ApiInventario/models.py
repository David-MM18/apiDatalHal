from django.db import models

class Category(models.Model):
    # Basado en image_d51898.png (category_table)
    id = models.BigIntegerField(primary_key=True)
    category = models.CharField(max_length=100)

    class Meta:
        managed = False # Agregamos esto para evitar conflictos si ya existe
        db_table = 'category_table'

class SupplierProduct(models.Model):
    # Basado en image_d50c9e.png (product_list_supplier_table)
    id = models.CharField(primary_key=True, max_length=150)
    id_supplier = models.BigIntegerField()
    id_category = models.BigIntegerField()
    price = models.FloatField()
    product_name = models.CharField(max_length=150)

    class Meta:
        managed = False  # <--- ESTO SOLUCIONA TU ERROR (E028)
        db_table = 'product_list_supplier_table'

class InventoryProduct(models.Model):
    # Basado en image_d50d56.png (products_table)
    id = models.CharField(primary_key=True, max_length=100)
    product = models.CharField(max_length=250)
    price = models.FloatField()
    stock = models.BigIntegerField()
    # Cambiamos a ForeignKey para que el Serializer pueda traer el nombre de la categoría
    id_category = models.ForeignKey(Category, on_delete=models.DO_NOTHING, db_column='id_category')
    id_supplier = models.BigIntegerField(null=True, blank=True)
    in_stock = models.BooleanField(default=True)
    last_supply_date = models.DateField(auto_now=True)

    class Meta:
        managed = False # También lo marcamos como false si la tabla ya existía
        db_table = 'products_table'