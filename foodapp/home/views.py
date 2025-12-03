from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home(request):
    return HttpResponse("^  Homepage  ^ , Categories: Fruits, Vegetables, Root Vegetables, Legumes, Leafy Greens")
