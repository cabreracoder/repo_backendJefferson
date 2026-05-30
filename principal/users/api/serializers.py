#esto me sirve para convertir los datos a json y viceversa, es decir,
#para serializar y deserializar los datos de los usuarios
from rest_framework import serializers
from users.models import User

#en esta clase se define el serializer para el modelo User,
#  que es el modelo de usuario personalizado que hemos creado.
# El serializer se encarga de convertir los datos del modelo a un formato que pueda
# ser enviado a través de la API, como JSON, y también de validar los datos que se reciben a través de la 
#API antes de guardarlos en la base de datos. En este caso, el serializer incluye
# los campos id, username, email, first_name, last_name, is_active del modelo User.
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name','is_active' ,'email', 'password', 'date_joined']