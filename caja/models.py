from django.db import models
from compra.models import Compra
from pedido.models import Pedido
from medio.models import Medio

class Caja(models.Model):
    fecha = models.DateTimeField(auto_now_add=True) 
    is_active = models.BooleanField(default=True)

    
    def __str__(self):
        return f"Caja {self.id} - {self.fecha}"


class CajaDetalle(models.Model):
    caja = models.ForeignKey(Caja, on_delete=models.CASCADE, related_name="detalles")
    medio_pago = models.ForeignKey(Medio, on_delete=models.SET_NULL, null=True, blank=True)  # Permitir nulo
    base = models.IntegerField(null=True, blank=True, default=0)
    compra = models.ForeignKey(Compra, on_delete=models.SET_NULL, null=True, blank=True)
    venta = models.ForeignKey(Pedido, on_delete=models.SET_NULL, null=True, blank=True)
    total = models.IntegerField(null=True, blank=True, default=0)

  
    def __str__(self):
        return f"Caja {self.caja.id} - {self.medio_pago.nombre} - Total: {self.total}"