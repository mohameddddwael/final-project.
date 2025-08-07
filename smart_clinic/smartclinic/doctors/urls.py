from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='doctor-home'),
    path('profile/', views.doctor_profile_view, name='doctor_profile'),
    path('profile/edit/', views.edit_doctor_profile_view, name='edit_doctor_profile'),
    path('<int:doctor_id>/', views.doctor_profile, name='doctor-details'),
   
]
