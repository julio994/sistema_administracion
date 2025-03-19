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
        """
        Suma los valores de total de todos los PedidoArticulo relacionados con este Pedido.
        """
        self.sub_total = self.articulos.aggregate(models.Sum('total'))['total__sum'] or 0
        self.save()

    def __str__(self):
        return f"Pedido {self.id} by {self.user}"

class PedidoArticulo(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name="articulos")
    articulo = models.ForeignKey(Articulo, on_delete=models.PROTECT)
    subproducto = models.ForeignKey(Subproducto, on_delete=models.SET_NULL, null=True, blank=True)
    valor = models.IntegerField(null=True, blank=True)
    cantidad = models.IntegerField(null=True, blank=True)
    total = models.IntegerField(null=True, blank=True)

    def save(self, *args, **kwargs):
        """
        Calcula el total antes de guardar y actualiza el subtotal del pedido.
        """
        if self.valor and self.cantidad:
            self.total = self.valor * self.cantidad  # Calcula el total si no está definido
        super().save(*args, **kwargs)  # Guarda el PedidoArticulo en la base de datos
        self.pedido.calcular_subtotal()  # Recalcula el subtotal del Pedido

   

    def __str__(self):
        return f"{self.pedido} - {self.articulo}"