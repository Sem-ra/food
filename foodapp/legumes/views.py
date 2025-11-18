from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def home(request):
    return HttpResponse("Legumes: Homepage")

def about(request):
    return HttpResponse("Legumes: information about Legumes")

def howToStore(request):
    return HttpResponse("Legumes: How to store")

def byUsage(request):
    return HttpResponse("Legumes: By Usage")

def nutritionAndHealth(request):
    return HttpResponse("Legumes: Vitamins&Minerals and Calories")