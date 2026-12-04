from django.contrib import admin
from GestionCabineMedical.AppointementApp.models import Appointment

@admin.action(description='update selected appointment')
def confirmAppointment(model,request,queryset):
    queryset.update(status="CONFIRMED")

@admin.register(Appointment)
class AppointmentAdminPersonaliser(admin.ModelAdmin):
    actions=[confirmAppointment]
    list_display=('reason','status','appointment_date')
    list_filter=('reason','prescription','status','duration_minutes')
    list_per_page=1
    list_editable=('status','appointment_date')
    search_fields=('status','reason')
    readonly_fields=('created_at','updated_at')
    fieldsets=(
        ('Docteur/patient',{'fields':('doctor','patient')}),
        ('rdv description',{'fields':('reason','status')}),
        ('rdv dates',{'fields':('appointment_date','duration_minutes')}),

    )
    
