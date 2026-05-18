from django.db import models

# ==========================================================
# MODELOS DE BASE DE DATOS (Managed=False)
# ==========================================================

# Mapeo de la tabla 'supplier_table'
class SupplierTable(models.Model):
    id = models.BigAutoField(primary_key=True)
    supplier = models.CharField(max_length=250, null=True, blank=True)
    phone_number = models.CharField(max_length=50, null=True, blank=True)
    email = models.CharField(max_length=150, null=True, blank=True)
    address = models.CharField(max_length=250, null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'supplier_table'

# Mapeo de la tabla 'category_table'
class CategoryTable(models.Model):
    id = models.BigAutoField(primary_key=True)
    category = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'category_table'

# Mapeo de la tabla 'products_table'
class ProductsTable(models.Model):
    # Clave primaria es VARCHAR(100) en el esquema
    id = models.CharField(primary_key=True, max_length=100) 
    product = models.CharField(max_length=250, null=True, blank=True)
    price = models.FloatField(null=True, blank=True)
    stock = models.BigIntegerField(default=0) # Usamos BigIntegerField para int8
    id_category = models.ForeignKey(CategoryTable, on_delete=models.DO_NOTHING, db_column='id_category', null=True)
    in_stock = models.CharField(max_length=20, default='Pendiente')
    last_supply_date = models.DateField(null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'products_table'

# Mapeo de las tablas de transacciones para el cálculo de stock
class AccountPayable(models.Model):
    # Definimos explícitamente que el ID es un CharField y es la PK
    id = models.CharField(primary_key=True, max_length=150, db_column='id') 
    id_supplier = models.ForeignKey(SupplierTable, on_delete=models.DO_NOTHING, db_column='id_supplier', null=True)
    date_register = models.DateField(db_column='date_create', null=True, blank=True)
    total_amount = models.FloatField(db_column='total', null=True, blank=True)
    state = models.CharField(max_length=50, null=True, blank=True) # Asegúrate que sea CharField
    description = models.CharField(max_length=250, null=True, blank=True)
    
    class Meta:
        managed = False
        db_table = 'account_payable'

class AccountPayableDetail(models.Model):
    id = models.BigAutoField(primary_key=True)
    id_product = models.CharField(max_length=100, null=True, blank=True, db_column='id_product')
    # Se añade la referencia a la tabla AccountPayable
    id_account_payable = models.ForeignKey(
        AccountPayable, 
        on_delete=models.CASCADE, 
        db_column='id_account_payable'
    )
    # Importante: El nombre del campo en la BD es 'quantity'
    quantity = models.FloatField(null=True, db_column='quantity_') 
    amount = models.FloatField(null=True, blank=True)

    class Meta:
        managed = False
        db_table = 'account_payable_detail'

class InvoiceTable(models.Model):
    id = models.BigAutoField(primary_key=True) 

    class Meta:
        managed = False
        db_table = 'invoice_table'

class InvoiceDetail(models.Model):
    id = models.BigAutoField(primary_key=True)
    id_product = models.CharField(max_length=100, null=True, blank=True)
    quantity = models.FloatField(null=True, blank=True)
    id_invoice = models.ForeignKey(InvoiceTable, on_delete=models.DO_NOTHING, db_column='id_invoice', null=True)

    class Meta:
        managed = False
        db_table = 'invoice_detail'


# EL MODELO PRODUCT_LIST_SUPPLIER_TABLE
class ProductListSupplierTable(models.Model):
    
    id = models.CharField(primary_key=True, max_length=150, db_column='id') 
    
    id_supplier = models.ForeignKey(
        'SupplierTable', 
        on_delete=models.DO_NOTHING, 
        db_column='id_supplier'
    )
    
    product_name = models.CharField(max_length=150, null=True, blank=True, db_column='product_name')

    id_category = models.ForeignKey(
        'CategoryTable', # O el nombre de tu modelo de categorías
        on_delete=models.DO_NOTHING,
        db_column='id_category' 
    )
    
    price = models.FloatField(db_column='price')

    class Meta:
        managed = False
        db_table = 'product_list_supplier_table'
        
class InvoiceTable(models.Model):
    id = models.BigAutoField(primary_key=True)
    # Datos del Cliente
    id_client = models.BigIntegerField(null=True, blank=True, db_column='id_client')
    client_phone = models.CharField(max_length=20, null=True, blank=True, db_column='client_phone')
    
    # Datos de la Venta
    total = models.FloatField(default=0.0, db_column='total')
    date_create = models.DateTimeField(auto_now_add=True, db_column='date_create')
    date_update = models.DateTimeField(auto_now=True, db_column='date_modify')
    
    # Datos de Pago
    payment_method = models.CharField(max_length=100, null=True, blank=True, db_column='id_payment_method')
    payment_reference = models.CharField(max_length=100, null=True, blank=True, db_column='payment_reference')
    is_payed = models.BooleanField(default=False, db_column='is_payed')
    id_user = models.BigIntegerField(null=True, blank=True, db_column='id_user')

    class Meta:
        managed = False
        db_table = 'invoice_table'

class InvoiceDetail(models.Model):
    id = models.BigAutoField(primary_key=True)
    id_invoice = models.ForeignKey(
        InvoiceTable, 
        on_delete=models.DO_NOTHING, 
        db_column='id_invoice', 
        related_name='details',
        null=True
    )
    id_product = models.CharField(max_length=100, null=True, blank=True, db_column='id_product')
    quantity = models.FloatField(null=True, blank=True, db_column='quantity')
    price_at_sale = models.FloatField(null=True, blank=True, db_column='price_at_sale')

    class Meta:
        managed = False
        db_table = 'invoice_detail'