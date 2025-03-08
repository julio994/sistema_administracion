from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=200, verbose_name="Nombre")
    descripcion = models.TextField(max_length=300)
    precio = models.DecimalField(max_digits=10, decimal_places=1)
    disponibilidad = models.BooleanField(default=True)
    foto = models.ImageField(upload_to="fotos", null=True, blank=True)

    def __str__(self):
        return self.nombre

class Subproducto(models.Model):
    producto_padre = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name="subproductos")
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.producto_padre.nombre} - {self.nombre}"
