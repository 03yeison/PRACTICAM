from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def saludo(request):
    return render(request,"1-index.html")

def cosa(request):
    return HttpResponse("celular")

def animal(request):
    return HttpResponse("raton")

def objeto(request):
    return HttpResponse("tijera")
    
def primeraVista(request):
    return render(request,"4-index.html")
def freeVista(request):
    return render(request,"3-index.html")
def golVista(request):
    return render(request,"2-index.html")