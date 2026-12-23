from rest_framework import serializers
from .models import Room

class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields= '__all__' #cách lấy tùy thuộc tính ví dụ fields = {"id", "room_number", "room_name"}