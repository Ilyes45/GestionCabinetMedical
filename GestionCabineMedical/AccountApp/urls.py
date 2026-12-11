from django.urls import path,re_path
from . import views
urlpatterns = [
    #path(route,views.method,name)
    path('home/<classe>/',views.home,name='appacount_home'),
    path('doctors/',views.doctorList,name='appacount_doctor'),
    path('doctorsLV/',views.doctorListView.as_view(),name='doctorLV'),
    path('doctors/<int:doctor_id>/', views.doctorDetails, name='doctorDetails'),
    
]