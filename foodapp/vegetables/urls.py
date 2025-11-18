from django.urls import path
from . import views


urlpatterns = [
    path('', views.home),
    path('homepage', views.home),
    path('about', views.about),
    path('season', views.bySeason),
    path('usage', views.byUsage),
    path('nutrition', views.nutritionAndHealth),

    
]
