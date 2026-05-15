from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    AreaFinanzasViewSet,
    AreaMarketingViewSet,
    AreaProduccionViewSet,
    AreaRRHHViewSet,
)

router = DefaultRouter()
router.register(r"produccion", AreaProduccionViewSet, basename="area-produccion")
router.register(r"rrhh", AreaRRHHViewSet, basename="area-rrhh")
router.register(r"marketing", AreaMarketingViewSet, basename="area-marketing")
router.register(r"finanzas", AreaFinanzasViewSet, basename="area-finanzas")

urlpatterns = [path("", include(router.urls))]

