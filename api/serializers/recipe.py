from rest_framework import serializers

import main.models as models
import api.serializers.relations as rl

class RecipeSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Recipe
        fields = '__all__'

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["recipe"] = rl.RecipeRelationsSerializer(instance.recipe).data
        data["reaction"] = rl.ReactionRelationSerializer(instance.reaction.all, many=True).data
        data["custom_user"] = rl.CustomUserRelationSerializer(instance)

class RecipeDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Recipe
        fields = "__all__"