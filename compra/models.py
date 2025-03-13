from django.db import models
from insumo.models import Insumo
from medio.models import Medio
from django.dispatch import receiver

class Compra(models.Model):
    fecha = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    medio_pago = models.ForeignKey(Medio, on_delete=models.CASCADE)

    def __str__(self):
        return f'Compra {self.id} - {self.fecha}'
    
class CompraInsumo(models.Model):
    compra = models.ForeignKey(Compra, related_name='detalles', on_delete=models.CASCADE)  # Relación uno a muchos con Compra
    insumo = models.ForeignKey(Insumo, on_delete=models.CASCADE)  # Relación uno a muchos con Insumo
    medida = models.CharField(max_length=100, verbose_name="tipo_medida")
    cantidad = models.IntegerField(default=0)  # Cantidad de insumos
    valor = models.DecimalField(max_digits=10, decimal_places=2, default=0)  # Precio del insumo

    def __str__(self):
        return f'{self.insumo.nombre} - {self.cantidad} '