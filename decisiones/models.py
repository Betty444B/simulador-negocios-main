from django.db import models

from apps.core.models import BaseModel


class DecisionCiclo(BaseModel):
    empresa = models.ForeignKey("empresas.Empresa", on_delete=models.CASCADE)
    ciclo = models.ForeignKey("ciclos.Ciclo", on_delete=models.PROTECT)
    area_produccion = models.OneToOneField(
        "areas_funcionales.AreaProduccion",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    area_rrhh = models.OneToOneField(
        "areas_funcionales.AreaRRHH",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    area_marketing = models.OneToOneField(
        "areas_funcionales.AreaMarketing",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    area_finanzas = models.OneToOneField(
        "areas_funcionales.AreaFinanzas",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    enviada = models.BooleanField(default=False)
    fecha_envio = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("empresa", "ciclo")

