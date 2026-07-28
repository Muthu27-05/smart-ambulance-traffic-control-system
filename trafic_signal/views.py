from django.shortcuts import render,redirect,get_object_or_404
from .form import *
from authentication.models import *
from .models import *

def tracker_view(request):
    all_signals = signals.objects.all()
    
    # Get the currently logged-in signal from session
    logged_signal_username = request.session.get('logged_signal')
    if not logged_signal_username:
        return redirect('/signal_login/')
    selected_signal = None
    
    if logged_signal_username:
        try:
            selected_signal = signals.objects.get(username=logged_signal_username)
        except signals.DoesNotExist:
            selected_signal = all_signals.first() if all_signals.exists() else None
    else:
        selected_signal = all_signals.first() if all_signals.exists() else None

    active_driver = None
    if request.user.is_authenticated:
        active_driver = request.user

    context = {
        'signals': all_signals,
        'selected_signal': selected_signal, # Pass the logged-in signal to template
        'active_driver': active_driver,
    }
    return render(request, 'traffic.html', context)




def signal_specific_history_view(request, signal_id):
    signal_obj = get_object_or_404(signals, id=signal_id)
    histories = History.objects.filter(username=signal_obj).order_by('-timestamp')
    
    context = {
        'histories': histories,
        'current_signal': signal_obj
    }
    return render(request, 'history.html', context)