from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r'agriculteurs', AgriculteurViewSet)
router.register(r'fermes', FermeViewSet)
router.register(r'cultures', CultureViewSet)
router.register(r'recommandations', RecommandationViewSet)
router.register(r'alertes', AlerteMeteoViewSet)
router.register(r'feedbacks', FeedbackViewSet)

urlpatterns = router.urls
