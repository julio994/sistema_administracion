from django.db import models
from complemento.models import Complemento, Subproducto
from categoria_producto.models import Categoria_producto

class Articulo(models.Model):
    nombre = models.CharField(max_length=200, verbose_name="Nombre")
    categoria_producto = models.ForeignKey(Categoria_producto, verbose_name="categoria", on_delete=models.CASCADE) 
    descripcion = models.TextField(max_length=300)
    precio = models.DecimalField(max_digits=10, decimal_places=1)
    disponibilidad = models.BooleanField(default=True)
    foto = models.ImageField(upload_to='articulos/', null=True, blank=True)
    complemento = models.ForeignKey(Complemento, on_delete=models.CASCADE, related_name="articulos", null=True, blank=True)


    def __str__(self):
        return self.nombre
