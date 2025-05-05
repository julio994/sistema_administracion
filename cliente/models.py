from django.db import models
from establecimiento.models import Establecimiento

class Cliente(models.Model):
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.CASCADE, null=True, blank=True)
    nombre = models.CharField(max_length=100, verbose_name="nombre")
    
    def __str__(self):
        return self.nombre