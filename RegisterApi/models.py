from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

# =================================================================
# Mapeo de la tabla position_employee
# =================================================================
class PositionEmployee(models.Model):
    # Asumimos que el ID es INTEGER ya que es una PK de una tabla preexistente
    id = models.IntegerField(primary_key=True) 
    position = models.CharField(max_length=100)

    class Meta:
        managed = False # Indica a Django que la tabla ya existe y no debe migrarla
        db_table = 'position_employee' # Nombre exacto de tu tabla en PostgreSQL
        verbose_name = 'Posición del Empleado'
        verbose_name_plural = 'Posiciones de Empleados'

    def __str__(self):
        return self.position

# =================================================================
# Manager Personalizado para UserTable
# =================================================================
class CustomUserManager(BaseUserManager):
    def create_user(self, name, email, password=None, id_position=None, **extra_fields): 
        if not email:
            raise ValueError('El email debe ser configurado')
        email = self.normalize_email(email)
        
        # id_position aquí es el objeto PositionEmployee pasado por el serializer
        user = self.model(
            name=name, 
            email=email, 
            id_position=id_position, 
            **extra_fields
        ) 
        
        user.set_password(password)
        user.save(using=self._db) 
        return user

    def create_superuser(self, name, email, password, id_position=1, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        # Buscar el objeto PositionEmployee para asignarlo
        try:
            default_position = PositionEmployee.objects.get(pk=id_position)
        except PositionEmployee.DoesNotExist:
            default_position = None
            
        return self.create_user(name, email, password, default_position, **extra_fields)


# =================================================================
# Mapeo de la tabla user_table (Autenticación)
# =================================================================
class UserTable(AbstractBaseUser, PermissionsMixin):
    id = models.BigAutoField(primary_key=True, db_column='id') 

    name = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    
    id_position = models.ForeignKey(
        'PositionEmployee', 
        on_delete=models.SET_NULL, 
        db_column='id_position', # Nombre exacto de la columna FK en la BD
        null=True,
        blank=True
    )
    
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    
    USERNAME_FIELD = 'name' 
    REQUIRED_FIELDS = ['email'] # id_position se maneja como opcional en el REQUIRED_FIELDS

    objects = CustomUserManager()

    class Meta:
        db_table = 'user_table'
        
    def __str__(self):
        return self.email
