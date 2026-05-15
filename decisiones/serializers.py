# apps/decisiones/serializers.py
from rest_framework import serializers

from .models import DecisionCiclo
from apps.areas_funcionales.serializers import (
    AreaProduccionSerializer,
    AreaRRHHSerializer,
    AreaMarketingSerializer,
    AreaFinanzasSerializer,
)


class DecisionCicloSerializer(serializers.ModelSerializer):
    area_produccion = AreaProduccionSerializer(required=False, allow_null=True)
    area_rrhh = AreaRRHHSerializer(required=False, allow_null=True)
    area_marketing = AreaMarketingSerializer(required=False, allow_null=True)
    area_finanzas = AreaFinanzasSerializer(required=False, allow_null=True)

    class Meta:
        model = DecisionCiclo
        fields = [
            "id",
            "empresa",
            "ciclo",
            "enviada",
            "fecha_envio",
            "area_produccion",
            "area_rrhh",
            "area_marketing",
            "area_finanzas",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["enviada", "fecha_envio"]