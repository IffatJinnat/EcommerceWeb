from django.shortcuts import render

from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to the online store!")

def store(request):
    return render(request, 'store/product_list.html')

