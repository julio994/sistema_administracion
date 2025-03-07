from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="nombre")
    
    def __str__(self):
        return self.nombre