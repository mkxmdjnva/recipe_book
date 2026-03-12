from rest_framework import serializers

import main.models as models

class RecipeRelationsSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Recipe
        fields = ("id")

class ReactionRelationSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Like
        fields = ("recipe", "user")

class CustomUserRelationSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CustomUser
        fields = ("role")