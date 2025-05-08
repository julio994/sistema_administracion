from django.db import models
from insumo.models import Insumo
from articulo.models import Articulo
from medida.models import Medida
from establecimiento.models import Establecimiento

class Receta(models.Model):
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.CASCADE, null=True, blank=True)
    articulo = models.OneToOneField(Articulo, on_delete=models.CASCADE, related_name='receta')

    def __str__(self):
        return f'{self.articulo.nombre} '

class RecetaDetalle(models.Model):
    receta = models.ForeignKey(Receta, related_name='detalles', on_delete=models.CASCADE)  # Relación uno a muchos con Compra
    insumo = models.ForeignKey(Insumo, on_delete=models.CASCADE)  # Relación uno a muchos con Insumo
    medida = models.ForeignKey(Medida, on_delete=models.CASCADE)  # Relación uno a muchos con Medida
    cantidad = models.IntegerField(default=0)  # Cantidad de insumos
    
    def __str__(self):
        return f'{self.insumo.nombre} - {self.cantidad} '