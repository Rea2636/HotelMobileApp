from django.contrib.auth.models import AbstractUser
from django.db import models
from cloudinary.models import CloudinaryField
from django.db.models import F, Q # chua hieu lam(1)

# Create your models here.
# ==== CAC CAU HINH ====
class UserRole(models.IntegerChoices):
    CUSTOMER = 1 , "Khách hàng"
    RECEPTIONIST = 2, "Lễ tân"
    HOUSEKEEPING = 3, "Buồng phòng"
    ADMIN = 4, "Quản trị viên"

#--TRẠNG THÁI--
class RoomStatus(models.IntegerChoices):
    AVAILABLE = 1,"Còn trống"
    OCCUPIED = 2, "Đang sử dụng"
    CHECKED_OUT = 3, "Cần trả phòng"
    CLEANING_REQUIRED = 4, "Cần dọn dẹp"

class BookingStatus(models.IntegerChoices):
    BOOKED = 1, "Đã đặt"
    PENDING = 2, "Đang giữ chỗ"
    CHECKED_IN = 3, "Đã nhận phòng"
    CHECKED_OUT = 4, "Đã trả phòng"  
    CANCELLED = 5, "Đã hủy đơn"

class PaymentMethod(models.IntegerChoices):
    CASH = 1, "Tiền mặt"
    BANK_TRANSFER = 2, "Chuyển khoản"
    
#--CẤU HÌNH PHÒNG--  
class RoomClass(models.IntegerChoices):
    STANDARD = 1, "TIÊU CHUẨN"
    VIP = 2, "CAO CẤP"

class BedConfiguration(models.TextChoices):
    SINGLE = "SINGLE", "1 giường đơn"
    DOUBLE = "DOUBLE", "1 giường đôi"
    TWO_SINGLE = "TWO_SINGLE", "2 giường đơn"
    SINGLE_AND_DOUBLE = "SINGLE_AND_DOUBLE", "1 giường đơn, 1 giường đôi"


class BaseModel(models.Model):
    created_date = models.DateTimeField(auto_now_add=True, null=True)
    updated_date = models.DateTimeField(auto_now=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True


# ==== PHAN KHACH HANG =====   
class User(AbstractUser):
    avatar = CloudinaryField(null=True)
    role = models.IntegerField(
        choices=UserRole.choices,
        default=UserRole.CUSTOMER
    )


class Customer(BaseModel):
    #t sua lai dung logic 
    customer_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=15, unique=True) 
    email = models.EmailField(unique=True)
    special_request = models.TextField(null=True)

    def __str__(self):
        return self.customer_name    


class Booking(BaseModel):
    checkin_time = models.DateTimeField()
    checkout_time = models.DateTimeField()
    booking_price = models.DecimalField(max_digits=10, decimal_places=2)
    booking_status = models.IntegerField(choices=BookingStatus.choices, default=BookingStatus.PENDING)
    #customer = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name='customer')
    room = models.ForeignKey('Room', on_delete=models.PROTECT, related_name='rooms')

    class Meta:
        # kiem tra ngay nhan < ngay tra
        constraints = [
            models.CheckConstraint(
                condition=Q(checkout_time__gt=F("checkin_time")),
                name="check_checkout_after_checkin",
                violation_error_message="Thời gian trả phòng phải sau thời gian nhận phòng.",
            )
        ] 
        
    def __str__(self):
        return self.pk


class CustomerInBooking(BaseModel):
    is_person_checkin = models.BooleanField(default=False)

    # co the la CASCASE
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT,related_name='customers')
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='bookings')


# Service
class Service(BaseModel):
    service_name = models.CharField(max_length=255, unique=True)
    service_price = models.DecimalField(max_digits=12, decimal_places=0)# chỉnh decimal_places về 0 tại mình xài vnd
    describe = models.TextField(null=True)
    avatar = CloudinaryField(null=True)

    def __str__(self):
        return self.service_name   


class ServiceBooking(BaseModel):
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    

#=========== PHÒNG =============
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
    
class Review(BaseModel):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='reviews')
    # để trống nghĩa là đánh giá chung về lưu trú
    service = models.ForeignKey(Service, on_delete=models.PROTECT, null=True, blank=True, related_name='reviews')
    comment = models.TextField(blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['booking', 'service'], name='unique_review_per_service')
        ]

class Invoice(BaseModel):
    booking = models.OneToOneField(Booking, on_delete=models.PROTECT, related_name='invoice')
    room_amount = models.DecimalField(max_digits=12, decimal_places=0)
    service_amount = models.DecimalField(max_digits=12, decimal_places=0, default=0)
    total_amount = models.DecimalField(max_digits=12, decimal_places=0)
    method = models.IntegerField(choices=PaymentMethod.choices)
    is_paid = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Hóa đơn {self.pk} - Booking {self.booking_id}"