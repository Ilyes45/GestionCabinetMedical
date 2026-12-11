from django.shortcuts import render
from django.http import HttpResponse,Http404
from . models import Doctor
from django.views.generic import ListView,DetailView,CreateView
from django.shortcuts import get_object_or_404
from .forms import doctorForm
# Create your views here.


#CRUD

#function base template 
def home(request,classe):
    return HttpResponse(f'<h1>welcome {classe} to the account app</h1>')

def doctorList(request):
    doctorsList = Doctor.objects.all()
    return render(request, 'Account/doctor_list.html', {'doctors': doctorsList})

# class bassed template

class doctorListView(ListView):
    model=Doctor
    template_name='Account/doctor_list.html'
    context_object_name='doctors'


def doctorDetails(request,doctor_id):
   # try:
    #    doctor=Doctor.objects.get(pk=doctor_id)
    #    doctor=Doctor.objects.get(pk=doctor_id)
    #except doctor.DoesNotExist:
    #    raise Http404('docyeur inexistant') 
    doctor=get_object_or_404(Doctor,pk=doctor_id) 
    context={
        'doctor':doctor,
        'rdvs':doctor.appointments.select_related('patient')
        
    }

    return render(request,'Account/doctor_details.html',context)  


class doctorDetailsView(DetailView):
    model=Doctor
    template_name='Account/doctor_details.html' 
    context_object_name='doctor'



class doctorDetailsView(CreateView):
    model=Doctor
    template_name='Account/form.htm'
    form_class=doctorForm