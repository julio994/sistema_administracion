from django.contrib import admin
from .models import Medida

# Register your models here.
class MedidaAdmin(admin.ModelAdmin):
    model = Medida
    list_display=['medida', 'descripcion']
    search_fields=['medida']
admin.site.register(Medida,MedidaAdmin)