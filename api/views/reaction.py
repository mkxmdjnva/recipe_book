from rest_framework.viewsets import ModelViewSet

import main.models as models
import api.serializers as serializer

class ReactionModelViewSet(ModelViewSet):
    queryset = models.Like.objects.all()
    serializer_class = serializer.ReactionSerializer