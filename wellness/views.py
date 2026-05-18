from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Appointment
from .forms import AppointmentForm
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# BOOK APPOINTMENT PAGE
@login_required
def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.user = request.user
            appointment.save()
            messages.success(request, "Appointment booked successfully!")
            return redirect('my_appointments')
    else:
        form = AppointmentForm()
    return render(request, 'wellness/book_appointment.html', {'form': form})

# VIEW USER'S APPOINTMENTS
@login_required
def my_appointments(request):
    appointments = Appointment.objects.filter(user=request.user).order_by('-date', '-time')
    return render(request, 'wellness/my_appointments.html', {'appointments': appointments})

# CANCEL APPOINTMENT
@login_required
def cancel_appointment(request, id):
    appointment = get_object_or_404(Appointment, id=id, user=request.user)
    appointment.delete()
    messages.success(request, "Appointment canceled successfully!")
    return redirect('my_appointments')

# API TO GET BOOKED SLOTS
def get_booked_slots(request):
    date_filter = request.GET.get('date')
    slots = Appointment.objects.all()
    if date_filter:
        slots = slots.filter(date=date_filter)
    data = [{'date': a.date.isoformat(), 'time': a.time} for a in slots]
    return JsonResponse({'slots': data})

# API TO SUBMIT APPOINTMENT
@csrf_exempt
def submit_appointment(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user = request.user if request.user.is_authenticated else None

            appointment = Appointment(
                user=user,
                full_name=data.get('full_name'),
                email=data.get('email'),
                phone=data.get('phone'),
                department=data.get('department'),
                doctor=data.get('doctor'),
                date=data.get('date'),
                time=data.get('time'),
                message=data.get('message')
            )
            appointment.save()

            return JsonResponse({'message': 'Appointment booked successfully!'})

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    return JsonResponse({'error': 'Invalid request'}, status=400)
