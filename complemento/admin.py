from django.contrib import admin
from .models import Complemento, Subproducto

class SubproductoInline(admin.TabularInline):
    model = Subproducto
    extra = 1  # Cuántos formularios vacíos aparecen por defecto

@admin.register(Complemento)
class ComplementoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'establecimiento']
    inlines = [SubproductoInline]

@admin.register(Subproducto)
class SubproductoAdmin(admin.ModelAdmin):
    list_display = ['producto_padre', 'insumo', 'precio']
