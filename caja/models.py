from datetime import datetime, timezone
from django.db import models
from django.core.exceptions import ValidationError
from medio.models import Medio
from compra.models import Compra
from pedido.models import Pedido
from gasto.models import Gasto 
from establecimiento.models import Establecimiento

class Caja(models.Model):
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.CASCADE, null=True, blank=True)
    abierta = models.BooleanField(default=False)  # Inicia desactivada
    fecha_apertura = models.DateTimeField(auto_now_add=True)
    fecha_cierre = models.DateTimeField(null=True, blank=True)
    total_compras = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_gastos = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_pedidos = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_medio= models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_general = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def save(self, *args, **kwargs):
        if self.abierta:
            # Verifica que no haya otra caja abierta distinta a esta
            if Caja.objects.filter(abierta=True).exclude(pk=self.pk).exists():
                raise ValidationError("Ya hay una caja abierta. Cierra la caja anterior antes de abrir una nueva.")
        super().save(*args, **kwargs)

    def abrir_caja(self, bases):
        """
        Se abre la caja con las bases de cada medio de pago.
        """
        if self.abierta:
            raise ValueError("La caja ya está abierta")

        self.abierta = True
        self.save()

        for medio, monto in bases.items():
            CajaBase.objects.create(caja=self, medio_pago=medio, base=monto)

    def cerrar_caja(self):
        """
        Cierra la caja y no permite más modificaciones.
        """
        self.abierta = False
        self.fecha_cierre = datetime.now(timezone.utc)  
        self.save()

    def calcular_totales(self):
        """
        Calcula los totales de compras, pedidos y gastos por medio de pago y el total general.
        """
        # Compras
        compras = Compra.objects.filter(caja=self).values('medio_pago').annotate(total=models.Sum('total'))
        total_compras = sum(item['total'] for item in compras if item['total'])
        
        # Pedidos
        pedidos = Pedido.objects.filter(caja=self).values('medio_pago').annotate(total=models.Sum('sub_total'))
        total_pedidos = sum(item['total'] for item in pedidos if item['total'])

        # Gastos desde la apertura de la caja
        gastos = Gasto.objects.filter(fecha__gte=self.fecha_apertura).values('medio_pago').annotate(total=models.Sum('valor'))
        total_gastos = sum(item['total'] for item in gastos if item['total'])
        

        # Actualización de campos
        self.total_compras = total_compras
        self.total_pedidos = total_pedidos
        self.total_gastos = total_gastos
        self.total_general = total_pedidos - total_compras - total_gastos  # Considera también los gastos
        self.save()

    def __str__(self):
        return f"Caja {'Abierta' if self.abierta else 'Cerrada'} - {self.fecha_apertura}"
    
class CajaBase(models.Model):
    caja = models.ForeignKey(Caja, on_delete=models.CASCADE, related_name="bases")
    medio_pago = models.ForeignKey(Medio, on_delete=models.CASCADE)
    base = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"Base {self.medio_pago.nombre}: {self.base}"