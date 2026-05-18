from django.db import models

# Create your models here.
class Sale(models.Model):
    product_name = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    sale_date = models.DateField()

    def __str__(self):
        return self.product_name