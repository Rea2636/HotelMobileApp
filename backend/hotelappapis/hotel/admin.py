from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Service, Customer

#tam thoi de User o day, sau nay tao user = token trong post man
admin.site.register(User, UserAdmin)
admin.site.register(Service)
admin.site.register(Customer)



