from rest_framework import serializers
from.models import plato 

class PlatoSerializer(serializers.ModelSerializer):
    class Meta:
        model= plato
        fields = ['id','codigo', 'nombre', 'descripcion', 'categoria', 'precio', 'disponible', 'tiempo_preparaion_min', 'calorias', 'es_vegetariano', 'nivel_picante']