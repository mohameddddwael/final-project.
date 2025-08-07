from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Welcome our App")


# Create your views here.
