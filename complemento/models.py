from django.db import models 
from establecimiento.models import Establecimiento
from insumo.models import Insumo

class Complemento(models.Model):
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.CASCADE, null=True, blank=True)
    nombre = models.CharField(max_length=200, verbose_name="Nombre")

    def __str__(self):
        return self.nombre

class Subproducto(models.Model):
    producto_padre = models.ForeignKey(Complemento, on_delete=models.CASCADE, related_name="subproductos")
    insumo = models.ForeignKey(Insumo, on_delete=models.CASCADE, related_name='subproductos')
    precio = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.producto_padre.nombre} - {self.insumo.nombre}"