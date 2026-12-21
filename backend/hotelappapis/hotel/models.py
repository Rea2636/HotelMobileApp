from django.contrib.auth.models import AbstractUser
from django.db import models
from cloudinary.models import CloudinaryField

# Create your models here.
# ==== CAC CAU HINH ====
class UserRole(models.IntegerChoices):
    CUSTOMER = 1 , "Khách hàng"
    RECEPTIONIST = 2, "Lễ tân"
    HOUSEKEEPING = 3, "Buồng phòng"
    ADMIN = 4, "Quản trị viên"

class RoomClass(models.TextChoices):
    STANDARD = "STANDARD", "Standard"
    VIP = "VIP", "VIP"


class RoomStatus(models.TextChoices):
    AVAILABLE = "AVAILABLE", "Available"
    OCCUPIED = "OCCUPIED", "Occupied"
    CLEANING_REQUIRED = "CLEANING_REQUIRED", "Cleaning required"
    CHECKED_OUT = "CHECKED_OUT", "Checked out"

class BedConfiguration(models.TextChoices):
    SINGLE = "SINGLE", "1 single bed"
    DOUBLE = "DOUBLE", "1 double bed"
    TWO_SINGLE = "TWO_SINGLE", "2 single beds"
    SINGLE_AND_DOUBLE = "SINGLE_AND_DOUBLE", "1 single bed, 1 double bed"


class BaseModel(models.Model):
    created_date = models.DateTimeField(auto_now_add=True, null=True)
    updated_date = models.DateTimeField(auto_now=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True


class User(AbstractUser):
    avatar = CloudinaryField(null=True)
    role = models.IntegerField(
        choices=UserRole.choices,
        default=UserRole.CUSTOMER
    )

# ==== PHAN KHACH HANG =====
# class Customer(BaseModel):
#     #tam thoi cho null va gia tri defaults, tranh loi makemigrations
#     name = models.CharField(max_length=255,default="khach hang")
#     phone = models.CharField(max_length=15, unique=True, null=True, blank=True) 
#     email = models.EmailField(unique=True, null=True, blank=True)
#     special_request = models.TextField(null=True, blank=True)

#     def __str__(self):
#         return self.name    

class Customer(BaseModel):
    #t sua lai dung logic 
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=15, unique=True) 
    email = models.EmailField(unique=True)
    special_request = models.TextField(null=True)

    def __str__(self):
        return self.name    


class Service(BaseModel):
    name = models.CharField(max_length=255, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    describe = models.TextField(null=True)
    avatar = CloudinaryField(null=True)

    def __str__(self):
        return self.name    



class RoomType(BaseModel):
    room_class = models.CharField(max_length=20, choices=RoomClass.choices)
    bed_configuration = models.CharField(max_length=40, choices=BedConfiguration.choices)

    class Meta:
        unique_together = ("room_class", "bed_configuration")

    def __str__(self):
        return f"{self.get_room_class_display()} - {self.get_bed_configuration_display()}"


class Room(BaseModel):
    room_number = models.CharField(max_length=10, unique=True)
    room_name = models.CharField(max_length=100)
    area = models.FloatField()
    price = models.DecimalField(max_digits=12, decimal_places=0)
    floor = models.PositiveIntegerField()
    max_guests = models.PositiveIntegerField()
    status = models.CharField(
        max_length=20,
        choices=RoomStatus.choices,
        default=RoomStatus.AVAILABLE,
    )
    room_type = models.ForeignKey(
        RoomType, on_delete=models.PROTECT, related_name="rooms"
    )

    def __str__(self):
        return f"{self.room_number} - {self.room_name}"