from rest_framework import serializers
from .models import Room, Service, Booking

#===== PHẦN KHÁCH HÀNG =====
class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields= ['id','service_name','service_price','describe','avatar']


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields= ['id','checkin_time','checkout_time','booking_price','room_id','user_id']


#===== PHẦN PHÒNG =====
class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields= '__all__' #cách lấy tùy thuộc tính ví dụ fields = {"id", "room_number", "room_name"}


