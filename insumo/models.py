from django.db import models
from django.utils import timezone
from estacion.models import Estacion
from medida.models import Medida

class Insumo(models.Model):
    nombre = models.CharField(max_length=100)
    estacion = models.ForeignKey(Estacion, verbose_name="estacion", on_delete=models.CASCADE) 
    medida = models.ForeignKey(Medida, verbose_name="medida", on_delete=models.CASCADE)
    cantidad_inicial = models.IntegerField(default=0 , null=True, blank=True)
    cantidad_compra = models.IntegerField(default=0,  null=True, blank=True)
    cantidad_venta = models.IntegerField(default=0,  null=True, blank=True)
    cantidad_total = models.IntegerField(default=0,  null=True, blank=True)
   
    def __str__(self):
        return self.nombre
    