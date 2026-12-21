from django.contrib.auth.models import AbstractUser
from django.db import models
from ckeditor.fields import RichTextField
from cloudinary.models import CloudinaryField

# Create your models here.
# ==== CAC CAU HINH ====
class UserRole(models.IntegerChoices):
    CUSTOMER = 1 , "Khách hàng"
    RECEPTIONIST = 2, "Lễ tân"
    HOUSEKEEPING = 3, "Buồng phòng"
    ADMIN = 4, "Quản trị viên"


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


