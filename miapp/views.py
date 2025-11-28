from django.shortcuts import render
from django.http import HttpResponse

def poema(request):
    return render(request, "./index.html")
def anime(request):
    return render(request, "./index2.html")
# Create your views here.
