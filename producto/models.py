from django.db import models

class Producto(models.Model):
    nombre= models.TextField(max_length=200, verbose_name="nombre")
    descripcion= models.TextField(max_length=300)
    precio=models.DecimalField(max_digits=10, decimal_places=1)
    disponibilidad= models.BooleanField(default=True)
    foto= models.ImageField(upload_to="fotos", null=True, blank=True)

    def __str__(self):
        return self.nombre