from django.db import models
from complemento.models import Complemento, Subproducto

class Articulo(models.Model):
    nombre = models.CharField(max_length=200, verbose_name="Nombre")
    descripcion = models.TextField(max_length=300)
    precio = models.DecimalField(max_digits=10, decimal_places=1)
    disponibilidad = models.BooleanField(default=True)
    foto = models.ImageField(upload_to='articulos/', null=True, blank=True)
    complemento = models.ForeignKey(Complemento, on_delete=models.CASCADE, related_name="articulos", null=True, blank=True)


    def __str__(self):
        return self.nombre
