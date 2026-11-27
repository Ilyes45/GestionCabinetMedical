from django.contrib import admin
from GestionCabineMedical.AppointementApp.models import Appointment

@admin.register(Appointment)
class AppointmentAdminPersonaliser(admin.ModelAdmin):
    list_display=('reason','status','appointment_date')
    list_filter=('reason','prescription','status','duration_minutes')
