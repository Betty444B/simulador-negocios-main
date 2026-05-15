# apps/decisiones/urls.py
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import DecisionCicloViewSet

router = DefaultRouter()
router.register(r"decisiones", DecisionCicloViewSet, basename="decision-ciclo")

urlpatterns = [path("", include(router.urls))]