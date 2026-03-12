from rest_framework.generics import (
    ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView, RetrieveAPIView
)

import main.models as models
import api.serializers as serializer

class RecipeListView(ListAPIView):
    queryset = models.Recipe.objects.all()
    serializer_class = serializer.RecipeSerializer


class RecipeCreateView(CreateAPIView):
    queryset = models.Recipe.objects.all()
    serializer_class = serializer.RecipeSerializer


class RecipeRetrieveView(RetrieveAPIView):
    queryset = models.Recipe.objects.all()
    serializer_class = serializer.RecipeDetailSerializer


class RecipeUpdateView(UpdateAPIView):
    queryset = models.Recipe.objects.all()
    serializer_class = serializer.ReactionSerializer


class RecipeDeleteView(DestroyAPIView):
    queryset = models.Recipe.objects.all()
    serializer_class = serializer.ReactionSerializer
