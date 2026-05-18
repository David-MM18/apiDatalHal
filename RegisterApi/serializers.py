from rest_framework import serializers
from django.contrib.auth import authenticate
from RegisterApi.models import UserTable, PositionEmployee 
from rest_framework.authtoken.models import Token

# =================================================================
# 🛑 NUEVO Serializer para obtener las posiciones
# =================================================================
class PositionEmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PositionEmployee
        fields = ('id', 'position')


class RegisterSerializer(serializers.ModelSerializer):
    # El frontend enviará el ID de la posición, y Django mapea al objeto FK
    id_position = serializers.PrimaryKeyRelatedField(
        queryset=PositionEmployee.objects.all(), 
        required=False,
        allow_null=True
    )

    class Meta:
        model = UserTable
        fields = ('id', 'name', 'email', 'password', 'id_position') 
        extra_kwargs = {
            'password': {'write_only': True} 
        }

    def create(self, validated_data):
        user = UserTable.objects.create_user(
            name=validated_data['name'], 
            email=validated_data['email'],
            password=validated_data['password'],
            id_position=validated_data.get('id_position')
        )
        return user
    
class LoginSerializer(serializers.Serializer):
    # Campo 'name' para el inicio de sesión
    name = serializers.CharField() 
    password = serializers.CharField(write_only=True)
    token = serializers.CharField(read_only=True)

    def validate(self, data):
        name = data.get('name')
        password = data.get('password')

        if name and password:
            user = authenticate(request=self.context.get('request'), 
                                 username=name, 
                                 password=password)

            if not user:
                msg = 'No se puede iniciar sesión con las credenciales proporcionadas.'
                raise serializers.ValidationError(msg, code='authorization')
        else:
            msg = 'Debes incluir "name" y "password".'
            raise serializers.ValidationError(msg, code='authorization')

        data['user'] = user
        return data

    def create(self, validated_data):
        user = validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        validated_data['token'] = token.key
        return validated_data
