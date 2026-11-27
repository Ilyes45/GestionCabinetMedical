from django.contrib import admin
from GestionCabineMedical.AccountApp.models import Doctor, Speciality, Patient, User

admin.site.register(User)
admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(Speciality)