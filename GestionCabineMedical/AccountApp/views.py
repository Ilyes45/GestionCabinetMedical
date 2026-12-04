from django.shortcuts import render
from django.http import HttpResponse
from . models import Doctor
# Create your views here.


#CRUD

#function base template 
def home(request):
    return HttpResponse('<h1>welcome to the account app</h1>')

def doctorList(request):
    doctorsList = Doctor.objects.all()
    return render(request, 'Account/doctor_list.html', {'doctors': doctorsList})

# class bassed template