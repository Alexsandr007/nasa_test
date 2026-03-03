from django.shortcuts import render
from .models import SliderItem


def index(request):
    slides = SliderItem.objects.select_related('image').all()
    return render(request, 'slider/index.html', {'slides': slides})