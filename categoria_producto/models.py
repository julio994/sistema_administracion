from django.db import models
from establecimiento.models import Establecimiento

class Categoria_producto(models.Model):
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100, verbose_name="nombre")
    description = models.TextField(max_length=200, verbose_name="descripcion")


    def __str__(self):
        return self.name