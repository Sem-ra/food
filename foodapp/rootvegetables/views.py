from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def home(request):
    return HttpResponse("Welcome... Root Vegetables: Homepage")

def about(request):
    return HttpResponse("Root Vegetables: Information about Root Vegetables")

def bySeason(request):
    return HttpResponse("Root Vegetables: Seasonal Produce...")

def byUsage(request):
    return HttpResponse("Root Vegetables: By Usage, How to Choose, Recipes")

def nutritionAndHealth(request):
    return HttpResponse("Root Vegetables: Vitamins&Minerals and Calori İnformation, Benefits")