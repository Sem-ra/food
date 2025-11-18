from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def home(request):
    return HttpResponse("Vegetables Homepage")

def about(request):
    return HttpResponse("Vegetables: Information about Vegetables")

def bySeason(request):
    return HttpResponse("Vegetables: Seasonal Produce (Summer and Winter)")

def byUsage(request):
    return HttpResponse("Vegetables: By Usage")

def nutritionAndHealth(request):
    return HttpResponse("Vegetables: Vitamins&Minerals and Benefits")