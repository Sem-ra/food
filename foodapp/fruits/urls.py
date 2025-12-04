from django.urls import path
from . import views
urlpatterns = [
    path('',views.home),
    path('homepage/',views.home),
    # path('about/',views.about),
    path('about/<int:aboutId>/',views.getFruitByAboutId),
    path('about/<str:about>/',views.getFruitByAbout,name="about_bilgiler"),
    path('types/<int:types_Id>/',views.getFruitsByTypesId),
    # path('<int:types_Id>/',views.getFruitsByTypesId),
    # path('types',views.types),
    path('types/<str:types>/',views.getFruitsByTypes),
    # path('season/',views.bySeason),
    path('season/<int:season_Id>/',views.getFruitBySeasonId),
    path('season/<str:season>/',views.getFruitBySeason, name="season_gelen"),
    path('usage/',views.byUsage),
    # path('nutrition/',views.nutritionAndHealth),
    path('nutrition/<int:nutritionId>/',views.getFruitByNutritionId),
    path('nutrition/<str:nutrition>/',views.getFruitByNutrition, name="nutrition_gelen"),


]
