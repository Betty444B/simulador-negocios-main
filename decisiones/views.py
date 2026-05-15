# apps/decisiones/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from django.shortcuts import get_object_or_404
from rest_framework.exceptions import PermissionDenied, ValidationError

from apps.usuarios.permissions import IsEstudiante
from apps.ciclos.models import Ciclo
from apps.empresas.models import Empresa

from .models import DecisionCiclo
from .serializers import DecisionCicloSerializer
from apps.areas_funcionales.serializers import (
    AreaProduccionSerializer,
    AreaRRHHSerializer,
    AreaMarketingSerializer,
    AreaFinanzasSerializer,
)


class DecisionCicloViewSet(viewsets.ModelViewSet):
    queryset = DecisionCiclo.objects.all().order_by("-created_at")
    serializer_class = DecisionCicloSerializer
    permission_classes = [IsEstudiante]

    def get_queryset(self):
        """Solo mostrar las decisiones del estudiante autenticado"""
        return self.queryset.filter(empresa__creador=self.request.user)

    @action(detail=False, methods=['post'], url_path='enviar')
    def enviar(self, request):
        """Endpoint para enviar la decisión completa de un ciclo"""
        user = request.user
        data = request.data

        empresa_id = data.get('empresa')
        ciclo_id = data.get('ciclo')

        if not empresa_id or not ciclo_id:
            raise ValidationError("Los campos 'empresa' y 'ciclo' son obligatorios.")

        # Validar que la empresa pertenezca al usuario
        empresa = get_object_or_404(Empresa, id=empresa_id, creador=user)

        # Validar estado del ciclo
        ciclo = get_object_or_404(Ciclo, id=ciclo_id, tenant=empresa.tenant)
        if ciclo.estado != Ciclo.ESTADO_ABIERTO:
            raise ValidationError("Solo puedes enviar decisiones cuando el ciclo está abierto.")

        # Verificar que no haya decisión enviada previamente
        if DecisionCiclo.objects.filter(
            empresa=empresa, ciclo=ciclo, enviada=True
        ).exists():
            raise ValidationError("Ya has enviado tu decisión para este ciclo.")

        # Obtener o crear la DecisionCiclo
        decision, _ = DecisionCiclo.objects.get_or_create(
            empresa=empresa,
            ciclo=ciclo,
            defaults={"enviada": False}
        )

        # Procesar cada área
        area_serializers = {
            'area_produccion': AreaProduccionSerializer,
            'area_rrhh': AreaRRHHSerializer,
            'area_marketing': AreaMarketingSerializer,
            'area_finanzas': AreaFinanzasSerializer,
        }

        for area_name, serializer_class in area_serializers.items():
            area_data = data.get(area_name)
            if area_data:
                area_data['empresa'] = empresa.id
                area_data['ciclo'] = ciclo.id

                # Si ya existe, actualizar; sino crear
                existing_area = getattr(decision, area_name)
                if existing_area:
                    serializer = serializer_class(existing_area, data=area_data, partial=True)
                else:
                    serializer = serializer_class(data=area_data)

                if serializer.is_valid():
                    area_instance = serializer.save()
                    setattr(decision, area_name, area_instance)
                else:
                    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # Marcar como enviada
        decision.enviada = True
        decision.fecha_envio = timezone.now()
        decision.save()

        serializer_response = DecisionCicloSerializer(decision)
        return Response(serializer_response.data, status=status.HTTP_201_CREATED)