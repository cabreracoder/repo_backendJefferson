# users/api/router.py

# Importamos el router de Django REST Framework
from rest_framework.routers import DefaultRouter

# Importamos nuestra vista
from .views import UserViewSet


# Creamos el router
router_user = DefaultRouter()


# Registramos el ViewSet
router_user.register(
    prefix='users',
    viewset=UserViewSet,
    basename='users'
)


# Exportamos las URLs
urlpatterns = router_user.urls