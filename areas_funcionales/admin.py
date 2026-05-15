from django.contrib import admin

from .models import AreaFinanzas, AreaMarketing, AreaProduccion, AreaRRHH


admin.site.register(AreaProduccion)
admin.site.register(AreaRRHH)
admin.site.register(AreaMarketing)
admin.site.register(AreaFinanzas)

