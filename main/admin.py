from django.contrib import admin

import main.models as models
# Register your models here.

@admin.register(models.CustomUser)
class CustomAdmin(admin.ModelAdmin):
    search_fields = ("id", "role")
    list_display_links = ("id",)
    list_display = ("id", "role", "created_at")

@admin.register(models.Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "image", "description")