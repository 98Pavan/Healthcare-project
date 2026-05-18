from django.urls import path
from . import views

urlpatterns = [
    path('book/', views.book_appointment, name='book_appointment'),
    path('my/', views.my_appointments, name='my_appointments'),
    path('cancel/<int:id>/', views.cancel_appointment, name='cancel_appointment'),

    # APIs for JS frontend
    path('api/booked_slots/', views.get_booked_slots, name='get_booked_slots'),
    path('api/submit_appointment/', views.submit_appointment, name='submit_appointment'),
]
