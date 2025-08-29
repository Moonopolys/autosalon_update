from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
from .models import *


def home(request: HttpRequest):
    cars = Car.objects.all()
    brands = Brand.objects.all()

    context = {
        'cars': cars,
        'brands': brands,
        'title': 'Barcha maqolalar'
    }

    return render(request, 'main/index.html', context)

def car_by_brand(request: HttpRequest, brand_id: int):
    cars = Car.objects.filter(brand_id=brand_id)
    brands = Brand.objects.all()
    context = {
        'cars': cars,
        'brands': brands,
        'title': Brand.objects.get(pk=brand_id).name
    }
    return render(request, "main/index.html", context)

def car_detail(request: HttpRequest, pk: int):
    cars = Car.objects.get(pk=pk)
    brands = Brand.objects.all()
    context = {
        "cars": cars,
        "brands": brands,
        "title": cars.name
    }
    return render(request, "main/detail.html", context)
