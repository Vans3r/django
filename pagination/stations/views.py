from django.shortcuts import render, redirect
from django.urls import reverse
import csv
from django.core.paginator import Paginator


from pagination.settings import BUS_STATION_CSV


def index(request):
    return redirect(reverse('bus_stations'))


def bus_stations(request):
    with open(r'C:\Users\ladno\PycharmProjects\django_receptions\pagination\data-398-2018-08-30.csv', encoding='UTF-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data = row
    page = Paginator(data, '10')
    context = {
        'bus_stations': data ,
        'page': page,
    }
    return render(request, 'stations/index.html', context)
