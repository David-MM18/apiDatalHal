from rest_framework import generics, permissions, status
from rest_framework.response import Response
# Importamos el nuevo serializador
from .serializers import LoginSerializer, RegisterSerializer, PositionEmployeeSerializer
from .models import PositionEmployee

# =================================================================
# 🛑 NUEVO ENDPOINT: Listar Posiciones de Empleados
# =================================================================
class PositionEmployeeList(generics.ListAPIView):
    """
    Endpoint para obtener la lista de todas las posiciones disponibles.
    """
    queryset = PositionEmployee.objects.all().order_by('position') # Ordenar por nombre del cargo
    serializer_class = PositionEmployeeSerializer
    permission_classes = (permissions.AllowAny,) # Abierto para el registro


class LoginAPIView(generics.GenericAPIView):
    """
    Endpoint para el inicio de sesión de usuarios.
    """
    permission_classes = (permissions.AllowAny,)
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.create(serializer.validated_data)
        user = serializer.validated_data['user']
        
        return Response({
            "token": data['token'],
            "name": user.name,
            "user_id": user.id,
            "message": "Inicio de sesión exitoso."
        }, status=status.HTTP_200_OK)

class RegisterAPIView(generics.CreateAPIView):
    """
    Endpoint para el registro de nuevos usuarios.
    """
    permission_classes = (permissions.AllowAny,)
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save() 

        return Response({
            "user_id": user.pk,
            "username": user.name,
            "email": user.email,
            "message": "Usuario registrado exitosamente en la tabla 'user_table'."
        }, status=status.HTTP_201_CREATED)
