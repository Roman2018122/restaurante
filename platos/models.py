from django.db import models

# Create your models here.
class platos (models.Model):
    id = models.AutoField(primary_key=True)
    codigo = models.CharField(max_length=20)
    nombre = models.CharField(max_length=250)
    descripcion = models.models.TextField()
    precio =  models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.CharField(max_length=250)
    disponible = models.BooleanField(default=True)
    tiempo_preparacion_min = models.IntegerField()
    calorias = models.IntegerField()
    es_vegetariano = models.BooleanField(default=True)
    nivel_picante = models.CharField (max_length=20, choices=[
        ('bajo', 'Bajo'),
        ('moderado', 'Moderado'),
        ('alto','Alto')
    ])
    
    def __str__(self):
         return self.nombre
     
    
