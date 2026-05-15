from django.contrib import admin

from .models import DecisionCiclo


@admin.register(DecisionCiclo)
class DecisionCicloAdmin(admin.ModelAdmin):
    list_display = ("id", "empresa", "ciclo", "created_at")
    list_filter = ("ciclo",)

