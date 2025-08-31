# from django.http import HttpResponse
from django.shortcuts import render

def homepage(request):
    # return HttpResponse("Belajar django , aku nak meletup.")
    return render(request, 'home.html')

def about(request):
    # return HttpResponse("Hai ini adalah web page about ku")
    return render(request, 'about.html')