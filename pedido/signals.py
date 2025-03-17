from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import PedidoArticulo

@receiver(post_save, sender=PedidoArticulo)
@receiver(post_delete, sender=PedidoArticulo)
def actualizar_sub_total(sender, instance, **kwargs):
    """Actualiza el sub_total del pedido cuando se agregue, modifique o elimine un PedidoArticulo."""
    instance.pedido.calcular_subtotal()
