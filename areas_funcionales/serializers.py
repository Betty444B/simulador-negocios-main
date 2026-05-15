# apps/areas_funcionales/serializers.py
from rest_framework import serializers

from .models import AreaProduccion, AreaRRHH, AreaMarketing, AreaFinanzas


class AreaProduccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AreaProduccion
        fields = [
            "id", "empresa", "ciclo", "capacidad", "unidades",
            "costo_variable", "calidad", "capex",
            "created_at", "updated_at"
        ]
        read_only_fields = ["empresa", "ciclo"]


class AreaRRHHSerializer(serializers.ModelSerializer):
    class Meta:
        model = AreaRRHH
        fields = [
            "id", "empresa", "ciclo", "empleados", "salario",
            "inv_capacitacion", "productividad",
            "created_at", "updated_at"
        ]
        read_only_fields = ["empresa", "ciclo"]


class AreaMarketingSerializer(serializers.ModelSerializer):
    class Meta:
        model = AreaMarketing
        fields = [
            "id", "empresa", "ciclo", "presupuesto", "precio_venta",
            "canal", "inv_id",
            "created_at", "updated_at"
        ]
        read_only_fields = ["empresa", "ciclo"]


class AreaFinanzasSerializer(serializers.ModelSerializer):
    class Meta:
        model = AreaFinanzas
        fields = [
            "id", "empresa", "ciclo", "caja", "endeudamiento",
            "credito", "dividendos", "inv_financiera",
            "created_at", "updated_at"
        ]
        read_only_fields = ["empresa", "ciclo"]