from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAdminUser
from equipos.models import Equipo
from equipos.api.serializers import EquipoSerializer


class EquipoViewSet(ModelViewSet):
    permission_classes = [IsAdminUser]
    serializer_class = EquipoSerializer
    queryset = Equipo.objects.all()