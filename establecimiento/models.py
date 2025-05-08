from django.db import models

class Establecimiento(models.Model):
    id = models.CharField(primary_key=True, max_length=20)  # ID personalizado ingresado por el usuario
    nombre = models.CharField(max_length=100)
    direccion = models.TextField(blank=True)
    logo = models.ImageField(upload_to='establecimiento/', null=True, blank=True)
    telefono = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.nombre
    
    