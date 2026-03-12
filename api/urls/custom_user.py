from rest_framework.routers import DefaultRouter

import api.views.custom_user as views

router= DefaultRouter()
router.register("CustomUser", views.CustomUserModelViewSet)

urlpatterns = router.urls
