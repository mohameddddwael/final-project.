from django import forms
from .models import Doctor  
class DoctorProfileForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = [
            'name', 'specialization', 'phone', 'email', 'gender',
            'available', 'license', 'clinic_address', 'schedule'
        ]
