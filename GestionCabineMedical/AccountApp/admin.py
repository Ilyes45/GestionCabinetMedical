from django.contrib import admin
from GestionCabineMedical.AccountApp.models import Doctor, Speciality, Patient, User
from GestionCabineMedical.AppointementApp.models import Appointment

class AppointmentStacked(admin.StackedInline):
    model=Appointment
    extra=1

class DoctorAdmin(admin.ModelAdmin):
    inlines=[AppointmentStacked]

admin.site.register(User)
admin.site.register(Patient)
admin.site.register(Doctor,DoctorAdmin)
admin.site.register(Speciality)