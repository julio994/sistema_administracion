from django.db import models 
from establecimiento.models import Establecimiento

class Complemento(models.Model):
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.CASCADE, null=True, blank=True)
    nombre = models.CharField(max_length=200, verbose_name="Nombre")

    def __str__(self):
        return self.nombre

class Subproducto(models.Model):
    producto_padre = models.ForeignKey(Complemento, on_delete=models.CASCADE, related_name="subproductos")
    nombre = models.CharField(max_length=100)
    precio = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.producto_padre.nombre} - {self.nombre}"