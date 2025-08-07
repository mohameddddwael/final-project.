from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from .forms import DoctorProfileForm 
from .models import Doctor
from .decorators import doctor_only  # pyright: ignore[reportMissingImports]

@login_required
@doctor_only
def doctor_profile_view(request):
    try:
        doctor = Doctor.objects.get(user=request.user)
    except Doctor.DoesNotExist:
        messages.error(request, "We couldn't find your doctor profile.")
        return redirect('edit_doctor_profile')

    context = {
        'doctor': doctor,
        'title': f"Doctor Profile - {doctor.name}",
    }
    return render(request, 'doctors/profile.html', context)

def doctor_profile(request, doctor_id):  
    doctor = get_object_or_404(Doctor, id=doctor_id) 
    return render(request, 'doctors/doctor_profile.html', {'doctor': doctor})

@login_required
@doctor_only
def edit_doctor_profile_view(request):
    doctor = get_object_or_404(Doctor, user=request.user)

    if request.method == 'POST':
        form = DoctorProfileForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect('doctor_profile')
    else:
        form = DoctorProfileForm(instance=doctor)

    return render(request, 'doctors/edit_profile.html', {'form': form})

def index(request):
    return HttpResponse("Welcome to our clinic")
