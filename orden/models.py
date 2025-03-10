from django.db import models
from django.contrib.auth.models import User

from producto.models import Producto, Subproducto
from medio.models import Medio
from cliente.models import Cliente

class Orden(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    order_date = models.DateTimeField(auto_now_add=True)
    medio_pago = models.ForeignKey(Medio, on_delete=models.CASCADE)
    sub_total = models.IntegerField(null=True, blank=True)

    def calcular_subtotal(self):
        self.sub_total = sum(self.ordenproducto_set.values_list("total", flat=True) or [0])
        self.save()

    def __str__(self):
        return f"orden {self.id} by {self.user}"


class OrdenProducto(models.Model):
    orden = models.ForeignKey(Orden, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    subproducto = models.ForeignKey(Subproducto, on_delete=models.SET_NULL, null=True, blank=True)
    valor = models.IntegerField(null=True, blank=True)
    cantidad = models.IntegerField(null=True, blank=True)
    total = models.IntegerField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if self.valor and self.cantidad:
            self.total = self.valor * self.cantidad  # 🔹 Calcula total
        super().save(*args, **kwargs)
        self.orden.calcular_subtotal()  # 🔹 Actualiza el subtotal de la orden

    def __str__(self):
        return f"{self.orden} - {self.producto}- {self.subproducto}" 