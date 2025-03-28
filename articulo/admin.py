from django.contrib import admin
from .models import Articulo

# Register your models here.
class ArticuloAdmin(admin.ModelAdmin):
    model = Articulo
    list_display=['nombre', 'precio']
    search_fields=['nombre']
admin.site.register(Articulo,ArticuloAdmin)