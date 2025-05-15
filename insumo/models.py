from django.db import models
from django.utils import timezone
from estacion.models import Estacion
from medida.models import Medida
from categoria_insumo.models import Categoria_insumo
from establecimiento.models import Establecimiento



class Insumo(models.Model):
    caja = models.ForeignKey('caja.Caja', on_delete=models.SET_NULL, null=True, blank=True)
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.CASCADE, null=True, blank=True)
    nombre = models.CharField(max_length=100)
    categoria_insumo = models.ForeignKey(Categoria_insumo, verbose_name="categoria", on_delete=models.CASCADE) 
    estacion = models.ForeignKey(Estacion, verbose_name="estacion", on_delete=models.CASCADE) 
    medida = models.ForeignKey(Medida, verbose_name="medida", on_delete=models.CASCADE)
    cantidad_inicial = models.IntegerField(default=0 , null=True, blank=True)
    cantidad_compra = models.IntegerField(default=0,  null=True, blank=True)
    cantidad_venta = models.IntegerField(default=0,  null=True, blank=True)
    cantidad_total = models.IntegerField(default=0,  null=True, blank=True)
   
    def save(self, *args, **kwargs):
        # Calculamos la cantidad total automáticamente
        self.cantidad_total = (self.cantidad_inicial or 0) + (self.cantidad_compra or 0) - (self.cantidad_venta or 0)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre