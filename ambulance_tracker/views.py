
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required(login_url='/login/')
def driver_view(request):
    return render(request, 'driver.html')

