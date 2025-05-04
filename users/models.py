# users/models.py
from django.contrib.auth.models import User
from django.db import models
from establecimiento.models import Establecimiento  # Asegúrate que el import es correcto

class PerfilUsuario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    establecimiento = models.ForeignKey(Establecimiento, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.establecimiento}"
