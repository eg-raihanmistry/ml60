from django.shortcuts import render
from django.http import HttpResponse
from django.conf import settings
# Create your views here.
import pickle

with open(f"{settings.BASE_DIR}/model.pkl", "rb") as file:
    model = pickle.load(file)

def home(request):
    prediction = None
    if request.method == "POST":
        temp = float(request.POST['temperature'])
        hue = float(request.POST['humidity'])
        ph = float(request.POST['phlabel'])
        water = float(request.POST['water_availablity'])
        season = float(request.POST['season'])

        data = [[temp, hue, ph, water, season]]
        prediction = model.predict(data)  

    return render(request, "index.html", {'prediction' : prediction})