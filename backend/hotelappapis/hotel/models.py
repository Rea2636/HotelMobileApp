from django.contrib.auth.models import AbstractUser
from django.db import models
from cloudinary.models import CloudinaryField
from django.db.models import F, Q
from jsonschema import ValidationError # chua hieu lam(1)

# Create your models here.
# ==== CAC CAU HINH ====
class UserRole(models.IntegerChoices):
    CUSTOMER = 1 , "Khách hàng"
    RECEPTIONIST = 2, "Lễ tân"
    HOUSEKEEPING = 3, "Buồng phòng"
    ADMIN = 4, "Quản trị viên"

#--TRẠNG THÁI--
class RoomStatus(models.TextChoices):
    AVAILABLE = "AVAILABLE","Còn trống"
    OCCUPIED = "OCCUPIED", "Đang sử dụng"
    CHECKED_OUT = "CHECKED_OUT", "Cần trả phòng"
    CLEANING_REQUIRED = "CLEANING_REQUIRED", "Cần dọn dẹp"

class BookingStatus(models.TextChoices):
    BOOKED = "BOOKED", "Đã đặt"
    PENDING = "PENDING", "Đang giữ chỗ"
    CHECKED_IN = "CHECKED_IN", "Đã nhận phòng"
    CHECKED_OUT = "CHECKED_OUT", "Đã trả phòng"  
    CANCELLED = "CANCELLED", "Đã hủy đơn"

class PaymentMethod(models.IntegerChoices):
    CASH = 1, "Tiền mặt"
    BANK_TRANSFER = 2, "Chuyển khoản"
    
#--CẤU HÌNH PHÒNG--  
class RoomClass(models.TextChoices):
    STANDARD = "STANDARD", "TIÊU CHUẨN"
    VIP = "VIP", "CAO CẤP"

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
    phone = models.CharField(max_length=15, unique=True, null=True)
    role = models.IntegerField(
        choices=UserRole.choices,
        default=UserRole.CUSTOMER
    )


class Customer(BaseModel):
    #t sua lai dung logic , tre con co the khong co phone, email
    customer_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=15, unique=True, null=True) 
    email = models.EmailField(unique=True, null=True)
    special_request = models.TextField(null=True)

    def __str__(self):
        return self.customer_name    


class Booking(BaseModel):
    checkin_time = models.DateTimeField()
    checkout_time = models.DateTimeField()
    booking_price = models.DecimalField(max_digits=10, decimal_places=2)
    booking_status = models.CharField(max_length= 40, choices=BookingStatus.choices, default=BookingStatus.PENDING)
    guest_name = models.CharField(max_length=255)
    guest_phone = models.CharField(max_length=15, unique=True, null=True) 

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='bookings')
    room = models.ForeignKey('Room', on_delete=models.PROTECT, related_name='bookings')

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
        return f"Booking #{self.pk}" 


class CustomerInBooking(BaseModel):
    is_checkin_person = models.BooleanField(default=False)

    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name='bookings') #co the la CASCASE
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='customers')

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['customer', 'booking'],
                name='unique_customer_in_booking'
            )
        ]    

    def clean(self):
        super().clean()
        if self.is_checkin_person:                                  # Kiểm tra nếu người này được đánh dấu là người check-in
            existing_checkin = CustomerInBooking.objects.filter(    # Tìm xem trong cùng booking đã có ai khác là người check-in chưa
                booking=self.booking,
                is_checkin_person=True
            ).exclude(pk=self.pk)                                   # Loại trừ chính bản ghi hiện tại khi đang cập nhật

            if existing_checkin.exists():
                raise ValidationError({
                    'is_checkin_person': 'Đơn đặt phòng này đã có người đại diện check-in rồi.'
                })
            
    def save(self, *args, **kwargs):
        self.full_clean()                 # Bắt buộc chạy clean() cả khi lưu bằng code/API chứ không chỉ qua Django Admin
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.customer} - Booking #{self.booking.pk}"    
    

class Service(BaseModel):
    service_name = models.CharField(max_length=255, unique=True)
    service_price = models.DecimalField(max_digits=12, decimal_places=0) # chỉnh decimal_places về 0 tại mình xài vnd
    describe = models.TextField(null=True)
    avatar = CloudinaryField(null=True)

    def __str__(self):
        return self.service_name   

# -Có thể dung ManyToManyField thây cho bảng này và các bảng khác
class BookingDetail(BaseModel):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='booking_details')
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='booking_details')
    

#=========== PHÒNG =============
class RoomType(BaseModel):
    room_class = models.CharField(max_length=40,choices=RoomClass.choices)  # đổi lại kiểu int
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
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    detail = models.ForeignKey(BookingDetail, on_delete=models.PROTECT, null=True, blank=True, related_name='reviews') # để trống nghĩa là đánh giá chung về lưu trú
    content = models.TextField(blank=True)


class Invoice(BaseModel):
    booking = models.OneToOneField(Booking, on_delete=models.PROTECT, related_name='invoice')
    room_amount = models.DecimalField(max_digits=12, decimal_places=0)
    service_amount = models.DecimalField(max_digits=12, decimal_places=0, default=0)
    total_amount = models.DecimalField(max_digits=12, decimal_places=0)
    method = models.IntegerField(choices=PaymentMethod.choices)
    is_paid = models.BooleanField(default=False)

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='invoices')
    customer_in_booking = models.ForeignKey(BookingDetail, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"Hóa đơn {self.pk} - Booking {self.booking_id}"