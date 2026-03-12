from rest_framework.viewsets import ModelViewSet

import main.models as models
import api.serializers as serializer

class CustomUserModelViewSet(ModelViewSet):
    queryset = models.CustomUser.objects.all()
    serializer_class = serializer.CustomUserSerializer