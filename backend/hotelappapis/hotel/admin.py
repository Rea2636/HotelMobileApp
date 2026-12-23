from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Room, RoomType, Service, User, Customer, BedConfiguration, RoomStatus, RoomClass, Booking, BookingDetail, Invoice, Review, CustomerInBooking

#tam thoi de User o day, sau nay tao user = token trong post man
admin.site.register(User, UserAdmin)


admin.site.register(Customer)
admin.site.register(Booking)
admin.site.register(CustomerInBooking)
admin.site.register(BookingDetail)
admin.site.register(Service)

admin.site.register(RoomType)
admin.site.register(Room)
admin.site.register(Review)


