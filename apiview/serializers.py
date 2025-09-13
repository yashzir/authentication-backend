from rest_framework import serializers
from .models import NewProducts,CustomUSer
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth.hashers import make_password


class NewProductsSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewProducts
        fields = '__all__'



class TokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super(TokenObtainPairSerializer, cls).get_token(user) # {"access"}
        token['first_name'] = user.first_name
        token['email'] = user.email
        token['phone'] = user.phone
        return token


class CustomUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = CustomUSer
        # fields = ('id', 'first_name', 'last_name', 'email', 'username', 'password', 'phone')
        fields = '__all__'
        extra_kwargs = {'password': {'write_only': True, 'required': True}}

    def create(self, validated_data):
        print(validated_data, "validated_data")
        password = validated_data.pop('password', None)


        user = CustomUSer(**validated_data)


        if password:
            user.password = make_password(password)
        user.save()
        return user