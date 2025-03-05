from django.contrib import admin
from .models import Estacion

# Register your models here.
class EstacionAdmin(admin.ModelAdmin):
    model = Estacion
    list_display=['nombre', 'descripcion']
    search_fields=['nombre']
admin.site.register(Estacion,EstacionAdmin)