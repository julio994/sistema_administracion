from django.db import models
from insumo.models import Insumo
from medio.models import Medio

class Compra(models.Model):
    fecha = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    medio_pago = models.ForeignKey(Medio, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre

class CompraInsumo(models.Model):
    compra = models.ForeignKey(Compra, on_delete=models.CASCADE, related_name="compra_insumos")
    insumo = models.ForeignKey(Insumo, on_delete=models.CASCADE, related_name="insumo_compras")
    medida = models.CharField(max_length=50)  
    cantidad = models.PositiveIntegerField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f'Gasto #{self.id} - {self.nombre} ({self.fecha.strftime("%Y-%m-%d")})'