from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import redirect, render
from django.urls import reverse

# Create your views here.
data={
    "citrus": "Fruits Types: Citrus Fruits",
    "tropical":"Fruits Types: Tropical Fruits",
    "stone":"Fruits Types: Stone Fruits",
    "berries":"Fruits Types: Berries Fruits",
    "pome":"Fruits Types: Pome Fruits",
    "melons":"Fruits Types: Melons Fruits",
}

dataSeason={
    "summer":"Summer season",
    "spring":"Spring season",
    "autumn":"autumn season",
    "winter":"winter season",
}
def home_(request):
    return HttpResponse("Homepage")

def home(request):
    return HttpResponse("Fruits: Homepage")

# def about(request):
#     return HttpResponse("Fruits: İnformation about Fruits")

dataAbout={
    "hakkinda":"yemek hakkinda her şey",
    "about":"food about",
}

def getFruitByAbout(request,about):
    try:
        text=dataAbout[about]
        return HttpResponse(text)
    except KeyError:
        return HttpResponseNotFound("aboutta bulunamadı")
    
def getFruitByAboutId(request,aboutId):
    text_list= list(dataAbout.keys())
    about=text_list[aboutId-1]
    redirect_url=reverse('about_bilgiler',args=[about])
    return redirect(redirect_url)
    # return redirect('/fruits/about/'+ about) 





# def types(request):
#     return HttpResponse ("Fruits Types: Citrus Fruits, Tropical Fruits, Berries, Stone Fruits, Pome Fruits, Melons ")

# def getFruitsByTypes(request,types):
#     text=""
#     if(types=="citrus"):
#         text="Fruits Types: Citrus Fruits"
#     elif(types=="tropical"):
#         text="Fruits Types: Tropical Fruits"
#     elif(types=="berries"):
#         text="Fruits Types: Berries Fruits"
#     elif(types=="stone"):
#         text="Fruits Types: Stone Fruits"
#     elif(types=="pome"):
#         text="Fruits Types: Pome Fruits"
#     elif(types=="melons"):
#         text="Fruits Types: Melons Fruits"
#     else:
#         text="hatali secim yaptiniz"
#     return HttpResponse(text)

def getFruitsByTypes(request, types):
    try:
        text=data[types]  
        return HttpResponse(text)
    except:
        return HttpResponseNotFound('Typesta sayfa bulunamadı hatası')



# def getFruitsByTypesId(request, types_Id):
#     text_list = list(data.keys())
#     # if types_Id > len(text_list):
#     # or types_Id <= 0:
#       # return HttpResponseNotFound('sayfa bulunamadı hatası')
    
#     category = text_list[types_Id-1]
    
#     text = data[category]
#     return HttpResponse(text)

def getFruitsByTypesId(request,types_Id):      
        text_list=list(data.keys())
        if types_Id > len(text_list):
            return HttpResponseNotFound(' TypesID için sayfa bulunamadı hatası')
        category=text_list[types_Id-1]
        return redirect('/fruits/types/' + category )


# def bySeason(request):
#     return HttpResponse("Fruits By Seasons")

def getFruitBySeason(request,season):
    try:
        text=dataSeason[season]
        return HttpResponse(text)
    except KeyError:
        return HttpResponseNotFound("Season sayfasında bulunamadı")

def getFruitBySeasonId(request,season_Id):
    text_list=list(dataSeason.keys())
    if season_Id > len(text_list):
        return HttpResponseNotFound("bu index için sayfa bulunamadı")
    season=text_list[season_Id-1]
    redirect_url=reverse('season_gelen', args=[season])
    return redirect(redirect_url)
    # return redirect('/fruits/season/' + season)

def byUsage(request):
    return HttpResponse("Fruits By Usage")

# def nutritionAndHealth(request):
#     return HttpResponse("Fruits vitamin and mineral content and calories")

dataNutrition={
    "vitamin":"nutrition vitamin",
    "mineral":"nutrition mineral",

}

def getFruitByNutrition(request,nutrition):
    try:
        text=dataNutrition[nutrition]
        return HttpResponse(text)
    except KeyError:
        return HttpResponseNotFound(" getFruitByNutrition sayfası bulunamdı.")


def getFruitByNutritionId(request,nutritionId):
    text_list=list(dataNutrition.keys())  
    nutrition=text_list[nutritionId-1]
    redirect_url=reverse('nutrition_gelen',args=[nutrition])
    return redirect(redirect_url)
    # return redirect('/fruits/nutrition/' + nutrition)   


