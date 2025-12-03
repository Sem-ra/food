from django.urls import path
from . import views
urlpatterns = [
    path('',views.home),
    path('homepage/',views.home),
    path('about/',views.about),
    path('types/<int:types_Id>/',views.getFruitsByTypesId),
    # path('<int:types_Id>/',views.getFruitsByTypesId),
    # path('types',views.types),
    path('types/<str:types>/',views.getFruitsByTypes),
    # path('season/',views.bySeason),
    path('season/<int:season_Id>/',views.getFruitBySeasonId),
    path('season/<str:season>/',views.getFruitBySeason),
    path('usage/',views.byUsage),
    path('nutrition/',views.nutritionAndHealth),

]
