from django.urls import path, include

urlpatterns = [
    path("", include("api.urls.recipe")),
    path("", include("api.urls.custom_user")),
    path("", include("api.urls.reaction")),
]