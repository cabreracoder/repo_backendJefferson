# user/api/views.py
# ModelViewSet nos permite crear automáticamente
# las operaciones CRUD para el modelo User.
from rest_framework.viewsets import ModelViewSet

from users.models import User
from users.api.serializers import UserSerializer


class UserViewSet(ModelViewSet):

    # Consulta de todos los usuarios
    queryset = User.objects.all()

    # Serializer que convierte los datos a JSON
    serializer_class = UserSerializer
