from rest_framework.serializers import ModelSerializer
from .models import Producto

class ProductoSerializer(ModelSerializer):
    class Meta:
        model=Producto
        fields=[
            'nombre',
            'descripcion',
            'precio',
            'disponibilidad', 
            'foto' 
        ]