from rest_framework import serializers

from main.models import reaction as models


class ReactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Like
        fields = "__all__"