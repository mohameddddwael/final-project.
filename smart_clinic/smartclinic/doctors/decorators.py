from django.http import HttpResponse
from django.shortcuts import redirect

def doctor_only(view_func):
    def wrapper_func(request, *args, **kwargs):
        if hasattr(request.user, 'doctor'):
            return view_func(request, *args, **kwargs)
        else:
            return HttpResponse("only doctors can excist this page")
    return wrapper_func
