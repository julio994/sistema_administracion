from django.db import models
from medio.models import Medio
from establecimiento.models import Establecimiento

class CategoriaGasto(models.Model):
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.CASCADE, null=True, blank=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.nombre

class Gasto(models.Model):
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.CASCADE, null=True, blank=True)
    fecha = models.DateTimeField(auto_now_add=True)
    categoria = models.ForeignKey(CategoriaGasto, on_delete=models.CASCADE, related_name="compra_insumos")
    nombre_gasto = models.CharField(max_length=100, verbose_name="nombre")
    description = models.TextField(max_length=200, verbose_name="descripcion")
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    medio_pago = models.ForeignKey(Medio, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre} - ${self.valor}"