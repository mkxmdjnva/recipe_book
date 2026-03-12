from rest_framework.routers import DefaultRouter

import api.views.reaction as views

router = DefaultRouter()
router.register("reaction", views.ReactionModelViewSet)
urlpatterns = router.urls
