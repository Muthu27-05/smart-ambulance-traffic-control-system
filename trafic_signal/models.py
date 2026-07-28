from django.db import models
from authentication.models import *

# Create your models here.



class History(models.Model):
    vehicle_id = models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    #signal_id
    username=models.ForeignKey(signals,on_delete=models.SET_NULL,null=True)
    distance = models.FloatField()
    status_message = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.vehicle_id} - {self.username} at {self.timestamp}"