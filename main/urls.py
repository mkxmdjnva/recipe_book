from django.urls import path

from . import views as views

urlpatterns=[
    path("", views.home),
    path("add_recipe/",views.add_recipe),
    path("all_recipe/", views.all_recipe, name='all_recipe'),
    path("see_all/", views.all_recipe, name='see_all'),
    # path("recipes/", views.recipe_list, name='recipe_list'),
    path("search/", views.search_recipes),
    path("home", views.home),
    path("login", views.login_view),
    path("logout", views.logout_view),
    path("register", views.register_view),
    path("recipe/update/<int:recipe_id>/", views.update_recipe),
    path("recipe/detail/<int:recipe_id>/", views.recipe_detail),
    path('all_recipe/', views.all_recipe),
    path('recipe/delete/<int:recipe_id>', views.delete_recipe),
    path("client/profile", views.client_profile),
    # path("profile/update/<int:profile_id>/", views.update_profile),
    path("profile/update/<int:profile_id>/", views.update_profile),
    path("logout/", views.logout_view, name='logout'),
    path("", views.home),
    path("add_recipe/", views.add_recipe, name='add_recipe'),
    path('recipes/', views.recipe_detail, name='recipe_list'), 
    path('recipe/<int:pk>/change/', views.recipe_update, name='recipe_update'),
    path('recipe/<int:pk>/delete/', views.delete_recipe, name='recipe_delete'),
]