# apps/areas_funcionales/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from apps.usuarios.permissions import IsEstudiante

from .models import AreaProduccion, AreaRRHH, AreaMarketing, AreaFinanzas
from .serializers import (
    AreaProduccionSerializer,
    AreaRRHHSerializer,
    AreaMarketingSerializer,
    AreaFinanzasSerializer,
)


class BaseAreaViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsEstudiante]
    http_method_names = ['get', 'post', 'patch', 'head', 'options']

    def get_queryset(self):
        queryset = super().get_queryset().filter(empresa__creador=self.request.user)
        ciclo_id = self.request.query_params.get('ciclo')
        if ciclo_id:
            queryset = queryset.filter(ciclo_id=ciclo_id)
        return queryset


class AreaProduccionViewSet(BaseAreaViewSet):
    queryset = AreaProduccion.objects.all()
    serializer_class = AreaProduccionSerializer


class AreaRRHHViewSet(BaseAreaViewSet):
    queryset = AreaRRHH.objects.all()
    serializer_class = AreaRRHHSerializer


class AreaMarketingViewSet(BaseAreaViewSet):
    queryset = AreaMarketing.objects.all()
    serializer_class = AreaMarketingSerializer


class AreaFinanzasViewSet(BaseAreaViewSet):
    queryset = AreaFinanzas.objects.all()
    serializer_class = AreaFinanzasSerializer