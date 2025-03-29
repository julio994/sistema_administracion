from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import PedidoArticulo  # Importa directamente tu modelo

@receiver(post_save, sender=PedidoArticulo)
def actualizar_pedido(sender, instance, **kwargs):
    instance.pedido.calcular_subtotal()
