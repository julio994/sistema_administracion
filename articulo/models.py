from django.db import models
from complemento.models import Complemento, Subproducto
from adicional.models import Adicional, ProductoAdicional
from categoria_producto.models import Categoria_producto
from establecimiento.models import Establecimiento

class Articulo(models.Model):
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.CASCADE, null=True, blank=True)
    nombre = models.CharField(max_length=200, verbose_name="Nombre")
    categoria_producto = models.ForeignKey(Categoria_producto, verbose_name="categoria", on_delete=models.CASCADE) 
    descripcion = models.TextField(max_length=300)
    precio = models.IntegerField(null=True, blank=True)
    disponibilidad = models.BooleanField(default=True)
    foto = models.ImageField(upload_to='articulos/', null=True, blank=True)
    complemento = models.ForeignKey(Complemento, on_delete=models.CASCADE, related_name="articulos", null=True, blank=True)
    adicional = models.ForeignKey(Adicional, on_delete=models.CASCADE, related_name="adicional", null=True, blank=True)


    def __str__(self):
        return self.nombre
