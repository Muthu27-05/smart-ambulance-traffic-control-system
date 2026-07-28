from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from .models import *

# Create your views here.
def openpage(request):
    return render(request,'openpage.html')
def user_login(request):
    if request.user.is_authenticated:
        return redirect('/ev/ambulance/')
    if request.method=='POST':
        user=authenticate(username=request.POST['username'],password=request.POST['password'])
        if user is not None:
            login(request,user)
            return redirect('/ev/ambulance/')
        else:
            context={
                'error':'*wrong password'
            }
            return render(request,'login.html',context)
    return render(request,'login.html')
def user_logout(request):
    logout(request)
    return redirect('/login/')
def signup(request):
    if request.method=='POST':
        user=User.objects.filter(username=request.POST['username']).exists()
        if not user:
            user=User(
            username=request.POST['username'],
            first_name=request.POST['firstname'],
            last_name=request.POST['lastname'],
            email=request.POST['email'],
            vehicle_id=request.POST['vehicleid'],
            vehicle_type=request.POST['vehicletype'],
            phone_number=request.POST['phone'],
            driver_image=request.FILES['image'],
            )
            user.set_password(request.POST['password'])
            user.save()
            return redirect('/login/')
        else:
            context={
                'error':'*username not available try another name'
            }
            return render(request,'signup.html',context)
    return render(request,'signup.html')

#views for traffic signals
def traffic_login(request):
    if request.method == 'POST':
        signal = request.POST['signalid']
        pwd = request.POST['password']
        
        try:
            obj = signals.objects.get(username=signal)
            if obj.password == pwd:
                # Save the logged-in signal username into session
                request.session['logged_signal'] = obj.username
                return redirect('/signal/tracker/')
            else:
                context = {
                    'error': 'wrong password'
                }
                return render(request, 'T_login.html', context)
        except signals.DoesNotExist:
            context = {
                'error': 'Signal ID not found'
            }
            return render(request, 'T_login.html', context)
            
    return render(request, 'T_login.html')
def T_signup(request):
    if request.method=='POST':
        user=signals.objects.filter(username=request.POST['signalid']).exists()
        if not user:
            user=signals(
            username=request.POST['signalid'],
            latitude=request.POST['latitude'],
            longitude=request.POST['longitude'],
            password=request.POST['password']
            )
            user.save()
            return redirect('/signal_login/')
        else:
            context={
                'error':'*username not available try another name'
            }
            return render(request,'T_signup.html',context)
    return render(request,'T_signup.html')
def T_logout(request):
    return redirect('/signal_login/')    
