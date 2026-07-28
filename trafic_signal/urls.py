from django.urls import path
from .views import *

urlpatterns = [
    path('tracker/',tracker_view, name='tracker'),
    path('signal-history/<int:signal_id>/', signal_specific_history_view, name='history'),
]