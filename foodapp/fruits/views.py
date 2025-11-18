from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def home_(request):
    return HttpResponse("Homepage")

def home(request):
    return HttpResponse("Fruits: Homepage")

def about(request):
    return HttpResponse("Fruits: İnformation about Fruits")

def types(request):
    return HttpResponse ("Fruits Types: Citrus Fruits, Tropical Fruits, Berries, Stone Fruits, Pome Fruits, Melons ")

def bySeason(request):
    return HttpResponse("Fruits By Seasons")

def byUsage(request):
    return HttpResponse("Fruits By Usage")

def nutritionAndHealth(request):
    return HttpResponse("Fruits vitamin and mineral content and calories")



