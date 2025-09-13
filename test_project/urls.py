"""
URL configuration for test_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from products.views import view_navbar,view_home,health_check
from apiview.views import *
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', health_check),
    path('home/', view_home),
    path('api/create-product/', CreateApiView.as_view()),
    path('api/get-product/<int:product_id>/', CreateApiView.as_view()),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api-auth/', include('rest_framework.urls')),
    path('api/signup/', StaffUSerCreate.as_view()),
    path('api/login/', LoginView.as_view()),
    path('api/g-crud/', NewProductsCreateView.as_view()),
    path('api/g-crud/<int:pk>/', NewProductsDetailView.as_view()),
    path('fetch-products/', fetch_products),
]
