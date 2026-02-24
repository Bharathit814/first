from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('virat kohli is the captain of rcb')