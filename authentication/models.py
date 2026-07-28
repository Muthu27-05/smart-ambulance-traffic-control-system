from django.db import models
from django.contrib.auth.models import AbstractUser
# Emergency vehicle user model
class User(AbstractUser):
    vehicle_id = models.CharField(max_length=50)
    vehicle_type=models.CharField(max_length=50)
    phone_number = models.CharField(max_length=15)
    driver_image = models.ImageField(upload_to='driver_images/', blank=True, null=True)
    

    def __str__(self):
        return f"{self.vehicle_id} - {self.username}"

# Traffic signal model
class signals(models.Model):
    username=models.CharField(max_length=100)
    latitude=models.FloatField(default=0.0)
    longitude=models.FloatField(default=0.0)
    password=models.CharField(max_length=100)
    def __str__(self):
        return self.username
