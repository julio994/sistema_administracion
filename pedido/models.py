from django.db import models
from django.contrib.auth.models import User
from articulo.models import Articulo
from complemento.models import Subproducto
from medio.models import Medio
from cliente.models import Cliente
from adicional.models import Adicional, ProductoAdicional
from establecimiento.models import Establecimiento 


class Pedido(models.Model):
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.CASCADE, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    order_date = models.DateTimeField(auto_now_add=True)
    medio_pago = models.ForeignKey(Medio, on_delete=models.CASCADE)
    sub_total = models.IntegerField(null=True, blank=True, default=0)

    def calcular_subtotal(self):
        return sum(detalle.total for detalle in self.articulos.all() if detalle.total is not None)

    def update_subtotal(self):
        self.sub_total = self.calcular_subtotal()
        self.save()

    def __str__(self):
        return f"Pedido {self.id} by {self.user}"
class PedidoArticulo(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name="articulos")
    articulo = models.ForeignKey(Articulo, on_delete=models.PROTECT)
    subproducto = models.ForeignKey(Subproducto, on_delete=models.SET_NULL, null=True, blank=True)
    productoadicional = models.ForeignKey(ProductoAdicional, on_delete=models.SET_NULL, null=True, blank=True)
    valor = models.IntegerField(null=True, blank=True)
    cantidad = models.IntegerField(null=True, blank=True)
    total = models.IntegerField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if self.valor and self.cantidad:
            self.total = self.valor * self.cantidad
        super().save(*args, **kwargs)
        self.pedido.update_subtotal()

        if hasattr(self.articulo, 'receta'):
            receta = self.articulo.receta
            for detalle in receta.detalles.all():
                insumo = detalle.insumo
                cantidad_total_vendida = detalle.cantidad * self.cantidad
                insumo.cantidad_venta = (insumo.cantidad_venta or 0) + cantidad_total_vendida
                insumo.save()

    def __str__(self):
        return f"{self.pedido} - {self.articulo}"