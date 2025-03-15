# pedido/models.py
from django.db import models
from django.contrib.auth.models import User
from articulo.models import Articulo
from complemento.models import Complemento, Subproducto
from medio.models import Medio
from cliente.models import Cliente

class Pedido(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    order_date = models.DateTimeField(auto_now_add=True)
    medio_pago = models.ForeignKey(Medio, on_delete=models.CASCADE)
    sub_total = models.IntegerField(null=True, blank=True)

    def calcular_sub_total(self):
        total = self.pedidoarticulo_set.aggregate(models.Sum('total'))['total__sum'] or 0
        self.sub_total = total
        self.save()

    def save(self, *args, **kwargs):
        self.calcular_sub_total()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"pedido {self.id} by {self.user}"


class PedidoArticulo(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    articulo = models.ForeignKey(Articulo, on_delete=models.PROTECT)
    subproducto = models.ForeignKey(Subproducto, on_delete=models.SET_NULL, null=True, blank=True)
    valor = models.IntegerField(null=True, blank=True)
    cantidad = models.IntegerField(null=True, blank=True)
    total = models.IntegerField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if self.valor and self.cantidad:
            self.total = self.valor * self.cantidad
        super().save(*args, **kwargs)
        self.pedido.calcular_subtotal()

    def __str__(self):
        return f"{self.pedido} - {self.articulo}"
