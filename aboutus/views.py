from django.http import HttpResponse


def index(request):
    return render(request,"aboutus/index.html")
from django.shortcuts import render

# Create your views here.
