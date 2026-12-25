from rest_framework import viewsets, generics
from .models import Room, Service, Booking
from hotel import serializers, paginators


# Create your views here.

class BookingViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Booking.objects.filter(is_active= True)
    serializer_class = serializers.BookingSerializer

    def get_queryset(self):                                       # http://127.0.0.1:8000/booking/?search_id=3  
        query = self.queryset                                     # cần chứng thực vì chứ thông tin nhạy cảm(user_id), xử lý sau, tạm thời demo
        booking_id = self.request.query_params.get('search_id')

        if booking_id:
            query = query.filter(id=booking_id)
        return query
    


class ServiceViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Service.objects.filter(is_active = True)
    serializer_class = serializers.ServiceSerializer
    pagination_class = paginators.ServicePaginator

#
class RoomViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Room.objects.filter(is_active = True)
    serializer_class = serializers.RoomSerializer
    pagination_class = paginators.RoomPaginator 
