from django.shortcuts import render

# Create your views here.
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIview
from .models import Plato
from .serealizers import PlatoSerializer


class platoList(APIview):
    def get(self, request):
        platos = Plato.objects.all()
        serializer =  PlatoSerializer(plato.many= True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = PlatoSerealizer(data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
         