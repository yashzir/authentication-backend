from django.shortcuts import render
from .models import ProductInfo
# Create your views here.
def view_navbar(request):
    return render(request, 'nav.html')

def view_home(request):
    products = ProductInfo.objects.all()
    print(products)
    return render(request, 'home.html', {'products': products})