from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from hotel import views


r = DefaultRouter()
r.register('rooms', viewset=views.RoomViewSet)
r.register('services', viewset=views.ServiceViewSet)
r.register('booking', viewset=views.BookingViewSet)

urlpatterns = [
    path('', include(r.urls)),
]
