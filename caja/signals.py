# signals.py
from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.core.exceptions import ValidationError
from .models import Caja

@receiver(pre_save, sender=Caja)
def asegurar_solo_una_caja_abierta(sender, instance, **kwargs):
    if instance.abierta:
        if Caja.objects.filter(abierta=True).exclude(pk=instance.pk).exists():
            raise ValidationError("Solo puede haber una caja abierta.")