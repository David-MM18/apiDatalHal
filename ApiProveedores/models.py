from django.db import models
from django.contrib.postgres.fields import ArrayField

# Tabla: supplier_table
class Supplier(models.Model):
    id = models.BigAutoField(primary_key=True)
    supplier = models.CharField(max_length=250, null=True, blank=True)
    phone_number = models.CharField(max_length=50, null=True, blank=True)
    email = models.CharField(max_length=150, null=True, blank=True)
    address = models.CharField(max_length=250, null=True, blank=True)
    description = models.CharField(max_length=250, null=True, blank=True)
    registration_date = models.DateField(auto_now_add=True, null=True, blank=True)
    state = models.BooleanField(default=True)
    rif = ArrayField(models.CharField(max_length=100), null=True, blank=True, db_column='Rif')

    class Meta:
        db_table = 'supplier_table'
        managed = False # La tabla ya existe en Postgres

# Tabla: supplier_column_mapping
class SupplierColumnMapping(models.Model):
    id = models.AutoField(primary_key=True)
    proveedor_id = models.IntegerField() 
    columna_archivo = models.CharField(max_length=100)
    columna_sistem = models.CharField(max_length=100)
    confirmation_co = models.IntegerField(default=0)

    class Meta:
        db_table = 'supplier_column_mapping'
        managed = False

# Tabla: product_list_supplier_table
class ProductListSupplier(models.Model):
    id = models.CharField(max_length=150, primary_key=True) 
    id_supplier = models.BigIntegerField(null=True, blank=True)
    id_category = models.BigIntegerField(null=True, blank=True)
    price = models.FloatField()
    product_name = models.CharField(max_length=150, null=True, blank=True)

    class Meta:
        db_table = 'product_list_supplier_table'
        managed = False