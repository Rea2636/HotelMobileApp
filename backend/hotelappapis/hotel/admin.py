from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Room, RoomType, Service, User, Customer

#tam thoi de User o day, sau nay tao user = token trong post man
admin.site.register(User, UserAdmin)
admin.site.register(Service)
admin.site.register(Customer)
admin.site.register(RoomType)
admin.site.register(Room)




