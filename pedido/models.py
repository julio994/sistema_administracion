from django.db import models
from django.contrib.auth.models import User
from articulo.models import Articulo
from complemento.models import Subproducto
from medio.models import Medio
from cliente.models import Cliente

class Pedido(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    order_date = models.DateTimeField(auto_now_add=True)
    medio_pago = models.ForeignKey(Medio, on_delete=models.CASCADE)
    sub_total = models.IntegerField(null=True, blank=True, default=0)

    def calcular_subtotal(self):
        """Suma los subtotales de cada artículo del pedido."""
        subtotal = sum(detalle.total for detalle in self.articulos.all())
        self.sub_total = subtotal
        return subtotal

    def save(self, *args, **kwargs):
        """Guarda el pedido con el subtotal actualizado."""
        if not self.pk:  # Si el pedido aún no existe en la BD, primero se guarda
            super().save(*args, **kwargs)
        self.sub_total = self.calcular_subtotal()  # Calcula y asigna el subtotal
        super().save(*args, **kwargs)  # Guarda con el subtotal actualizado

    def __str__(self):
        return f"Pedido {self.id} by {self.user}"

class PedidoArticulo(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name="articulos")
    articulo = models.ForeignKey(Articulo, on_delete=models.PROTECT)
    subproducto = models.ForeignKey(Subproducto, on_delete=models.SET_NULL, null=True, blank=True)
    valor = models.IntegerField(null=True, blank=True)
    cantidad = models.IntegerField(null=True, blank=True)
    total = models.IntegerField(null=True, blank=True)

    def calcular_subtotal(self):
        """Calcula el subtotal basado en la cantidad y el precio del artículo."""
        if self.valor and self.cantidad:
            self.total = self.valor * self.cantidad
        return self.total

    def save(self, *args, **kwargs):
        """Calcula el subtotal y actualiza el pedido al guardar."""
        self.total = self.calcular_subtotal()
        super().save(*args, **kwargs)
        self.pedido.calcular_subtotal()  # Recalcula el subtotal del pedido después de guardar

    def __str__(self):
        return f"{self.pedido} - {self.articulo}"