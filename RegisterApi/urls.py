from django.urls import path
from .views import RegisterAPIView, LoginAPIView, PositionEmployeeList

# Define los patrones de URL para tu aplicación
urlpatterns = [
    # 🛑 Endpoint para obtener las posiciones
    path('positions/', PositionEmployeeList.as_view(), name='position-list'),
    
    # Endpoints de autenticación
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
]
