from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home(request):
    return HttpResponse("Leaf Greens: Homepage...")

def about(request):
    return HttpResponse("Leaf Greens: information about Leaf Greens")

def bySeason(request):
    return HttpResponse("Leaf Greens: Seasonal Produces")

def byUsage(request):
    return HttpResponse("Leaf Greens:Leaf Greens By Usage")

def nutritionAndHealth(request):
    return HttpResponse("Leaf Greens: Vitamins&Minerals and Calories, Benefits")