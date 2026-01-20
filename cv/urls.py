from rest_framework.routers import DefaultRouter
from .views import CVViewSet

router = DefaultRouter()
router.register(r'cv', CVViewSet, basename='cv')

urlpatterns = router.urls
