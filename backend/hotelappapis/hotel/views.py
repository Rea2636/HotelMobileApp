from rest_framework import viewsets, generics
from .models import Room
from hotel import serializers

# Create your views here.

class RoomViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Room.objects.filter(is_active = True)
    serializer_class = serializers.RoomSerializer
    