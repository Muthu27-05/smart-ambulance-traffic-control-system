from django.urls import path
from .views import *

urlpatterns = [
    path('',openpage),
    path('login/',user_login),
    path('logout/',user_logout),
    path('signup/',signup),#for traffic signals
    path('signal_login/',traffic_login),
    path('t_signup/',T_signup),
    path('t_logout/',T_logout)
]