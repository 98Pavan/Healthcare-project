from django.contrib import admin
from .models import Appointment

# -----------------------------
# Appointment Admin
# -----------------------------
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'email',
        'phone',
        'department',
        'doctor',
        'date',
        'time',
        'user',        # shows which user booked
        'created_at'
    )
    list_filter = ('department', 'doctor', 'date')
    search_fields = ('full_name', 'email', 'phone', 'doctor')
    ordering = ('-date', '-time')
