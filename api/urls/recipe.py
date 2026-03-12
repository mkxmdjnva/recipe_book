from django.urls import path

import api.views.recipe as views

urlpatterns = [
    path("recipes", views.RecipeListView.as_view()),
    path("recipes/", views.RecipeCreateView.as_view()),
    path("recipes/<int:pk>", views.RecipeRetrieveView.as_view()),
    path("recipes/<int:pk>/", views.RecipeUpdateView.as_view()),
    path("recipes/delete/<int:pk>/", views.RecipeDeleteView.as_view()),
]
