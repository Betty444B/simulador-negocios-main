from django.db import models

from apps.core.models import BaseModel


class AreaProduccion(BaseModel):
    empresa = models.ForeignKey("empresas.Empresa", on_delete=models.CASCADE)
    ciclo = models.ForeignKey("ciclos.Ciclo", on_delete=models.PROTECT)
    capacidad = models.PositiveIntegerField(default=0)
    unidades = models.PositiveIntegerField(default=0)
    costo_variable = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    calidad = models.DecimalField(max_digits=5, decimal_places=2, default=1.0)
    capex = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    class Meta:
        unique_together = ("empresa", "ciclo")


class AreaRRHH(BaseModel):
    empresa = models.ForeignKey("empresas.Empresa", on_delete=models.CASCADE)
    ciclo = models.ForeignKey("ciclos.Ciclo", on_delete=models.PROTECT)
    empleados = models.PositiveIntegerField(default=0)
    salario = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    inv_capacitacion = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    productividad = models.DecimalField(max_digits=5, decimal_places=2, default=1.0)

    class Meta:
        unique_together = ("empresa", "ciclo")


class AreaMarketing(BaseModel):
    CANAL_DIGITAL = "digital"
    CANAL_TRADICIONAL = "tradicional"
    CANAL_MIXTO = "mixto"
    CANAL_CHOICES = [
        (CANAL_DIGITAL, "Digital"),
        (CANAL_TRADICIONAL, "Tradicional"),
        (CANAL_MIXTO, "Mixto"),
    ]

    empresa = models.ForeignKey("empresas.Empresa", on_delete=models.CASCADE)
    ciclo = models.ForeignKey("ciclos.Ciclo", on_delete=models.PROTECT)
    presupuesto = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    precio_venta = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    canal = models.CharField(max_length=20, choices=CANAL_CHOICES, default=CANAL_DIGITAL)
    inv_id = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    class Meta:
        unique_together = ("empresa", "ciclo")


class AreaFinanzas(BaseModel):
    empresa = models.ForeignKey("empresas.Empresa", on_delete=models.CASCADE)
    ciclo = models.ForeignKey("ciclos.Ciclo", on_delete=models.PROTECT)
    caja = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    endeudamiento = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    credito = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    dividendos = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    inv_financiera = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    class Meta:
        unique_together = ("empresa", "ciclo")

