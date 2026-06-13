from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Proceso
from .serializers import ProcesoCompletoSerializer, ProcesoMetadataSerializer

class ProcesoViewSet(viewsets.ModelViewSet):
    """
    ViewSet para listar, crear, actualizar y eliminar procesos.
    Asegura la validación automática a través de los serializadores.
    """
    # Para desarrollo, permitiremos Any, pero en prod debería ser IsAuthenticated
    # permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # En una app real filtraríamos por el usuario: return Proceso.objects.filter(usuario=self.request.user)
        return Proceso.objects.all()

    def get_serializer_class(self):
        if self.action == 'list':
            return ProcesoMetadataSerializer
        return ProcesoCompletoSerializer

    def perform_create(self, serializer):
        # Asignaremos un usuario por defecto si no hay autenticación para simplificar el test local
        # En prod: serializer.save(usuario=self.request.user)
        from django.contrib.auth.models import User
        user, _ = User.objects.get_or_create(username='test_user', email='test@example.com')
        serializer.save(usuario=user)
