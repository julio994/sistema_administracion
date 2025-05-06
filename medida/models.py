from django.db import models
from establecimiento.models import Establecimiento


class Medida(models.Model):
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.CASCADE, null=True, blank=True)
    medida = models.CharField(max_length=100, verbose_name="medida")
    descripcion = models.CharField(max_length=200, verbose_name="descripcion")


    def __str__(self):
        return self.medida