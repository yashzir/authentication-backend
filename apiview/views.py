from django.shortcuts import render

# Create your views here.
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import NewProductsSerializer
from .models import NewProducts
from django.core.exceptions import ObjectDoesNotExist

from django.shortcuts import render
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import status, permissions

from .serializers import *
class CreateApiView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):
        name = request.data.get('name')
        print(name)
        serializer = NewProductsSerializer(data=request.data)
        print(serializer, "sssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss")
        if serializer.is_valid():
            serializer.save()
            return Response({"Success": "Data Created Successfully", "data": serializer.data})
        else:
            return Response({"error": serializer.errors})
        
    def get(self, request, product_id):
        try:
            product = NewProducts.objects.get(id=product_id)
        except ObjectDoesNotExist:
            return Response({"error": "Product Not Found!"})
        except Exception as e:
            return Response({"Error": str(e)})
        serializer = NewProductsSerializer(product)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    def put(self, request, product_id):
        product = NewProducts.objects.get(id=product_id)
        serializer = NewProductsSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"Success": "Data Updated Successfully", "data": serializer.data})
        else:
            return Response({"error": serializer.errors})
    
    def delete(self, request, product_id):
        product = NewProducts.objects.get(id=product_id)
        product.delete()
        return Response({"Success": "Data deleted!"}, status=status.HTTP_201_CREATED)






# Create your views here.
class LoginView(TokenObtainPairView):
    permission_classes = (permissions.AllowAny,)
    serializer_class = TokenObtainPairSerializer

class StaffUSerCreate(APIView):
    permission_classes = (permissions.AllowAny,)
    def post(self, request):
        serializer = CustomUserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()  # Save the new user with hashed password
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 
    

from rest_framework import generics

class NewProductsCreateView(generics.ListCreateAPIView):
    permission_classes = (permissions.AllowAny,)
    queryset = NewProducts.objects.all()
    serializer_class = NewProductsSerializer


class NewProductsDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = (permissions.AllowAny,)
    queryset = NewProducts.objects.all()
    serializer_class = NewProductsSerializer


from rest_framework.decorators import api_view,permission_classes
import requests
@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def fetch_products(request):
    url = 'https://dummyjson.com/products'
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return Response(data, status=status.HTTP_200_OK)
        else:
            return Response({"error": "Failed to fetch data"}, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)