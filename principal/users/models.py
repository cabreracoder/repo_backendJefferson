# Importamos el módulo models de Django
# Sirve para crear las tablas y campos de la base de datos
from django.db import models

# Importamos AbstractUser para personalizar el modelo de usuario
# y BaseUserManager para crear un administrador personalizado
from django.contrib.auth.models import AbstractUser, BaseUserManager


# Creamos un administrador personalizado para el modelo User
class UserManager(BaseUserManager):

    # Método para crear usuarios normales, usamos el **extra_fields para recibir campos adicionales
    def create_user(self, username, email, password=None, **extra_fields):

        # Validamos que el username no esté vacío
        if not username:
            raise ValueError('El username es obligatorio')

        # Validamos que el email no esté vacío
        if not email:
            raise ValueError('El email es obligatorio')

        # Normalizamos el email
        # Ejemplo: TEST@GMAIL.COM -> test@gmail.com
        email = self.normalize_email(email)

        # Creamos una instancia del usuario
        user = self.model(
            username=username,
            email=email,
            **extra_fields
        )

        # Encriptamos la contraseña
        # Nunca se guarda en texto plano
        user.set_password(password)

        # Guardamos el usuario en la base de datos
        user.save(using=self._db)

        # Retornamos el usuario creado
        return user

    # Método para crear superusuarios (administradores)
    def create_superuser(self, username, email, password=None, **extra_fields):

        # Definimos permisos especiales del administrador
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        # Llamamos al método create_user para crear el superusuario
        return self.create_user(
            username=username,
            email=email,
            password=password,
            **extra_fields
        )


# Creamos nuestro modelo personalizado de usuario
# Heredamos de AbstractUser para mantener funcionalidades de Django
class User(AbstractUser):

    # Campo email único
    # No se pueden repetir correos en la base de datos
    email = models.EmailField(unique=True)

    # Asignamos el administrador personalizado
    objects = UserManager()

    # Método que define cómo se mostrará el usuario
    # Ejemplo: en el panel admin de Django
    def __str__(self):
        return self.username