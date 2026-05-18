from django.urls import path
from .views import MonthlySalesView

urlpatterns = [
    path('sales/monthly/', MonthlySalesView.as_view(), name='monthy-sales'),
]