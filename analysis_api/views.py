from django.shortcuts import render
from django.db.models import Sum
from django.db.models.functions import ExtractMonth
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Sale

class MonthlySalesView(APIView):
    def get(self, request):
        monthly_sales = Sale.objects.annotate(month = ExtractMonth('sale_date')).values('month').annotate(total_sales = Sum('amount')).order_by('month')

        data = list(monthly_sales)

        return Response(data)
