from django.urls import path
from . import views
urlpatterns = [
    #path(route,views.method,name)
    path('home/',views.home,name='appacount_home'),
    path('doctors/',views.doctorList,name='appacount_doctor')
    
]