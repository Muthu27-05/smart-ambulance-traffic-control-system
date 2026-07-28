from django.urls import path
from .views import *

urlpatterns = [
    path('ambulance/',driver_view, name='driver'),
    
]
