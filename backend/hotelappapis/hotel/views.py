from rest_framework import viewsets, generics
from .models import Room, Service, Booking
from hotel import serializers

# Create your views here.

class BookingViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Booking.objects.filter(is_active= True)
    serializer_class = serializers.BookingSerializer

    # http://127.0.0.1:8000/booking/?search_id=3
    # cần chứng thực vì chứ thông tin nhạy cảm(user_id), xử lý sau, tạm thời demo
    def get_queryset(self):
        query = self.queryset
        booking_id = self.request.query_params.get('search_id')

        if booking_id:
            query = query.filter(id=booking_id)

        return query


class ServiceViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Service.objects.filter(is_active = True)
    serializer_class = serializers.ServiceSerializer


#
class RoomViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Room.objects.filter(is_active = True)
    serializer_class = serializers.RoomSerializer