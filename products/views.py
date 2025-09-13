from django.shortcuts import render
from .models import ProductInfo
from django.http import HttpResponse
# Create your views here.
def view_navbar(request):
    return render(request, 'nav.html')

def health_check(request):
    return HttpResponse("App is running!")

def view_home(request):
    products = ProductInfo.objects.all()
    print(products)
    return render(request, 'home.html', {'products': products})