from django.contrib import admin
from .models import Orden, OrdenProducto


class OrdenProductoInlineAdmin(admin.TabularInline):
    model = OrdenProducto
    extra = 0


class OrdenAdmin(admin.ModelAdmin):
    model = Orden
    inlines = [OrdenProductoInlineAdmin]


admin.site.register(Orden, OrdenAdmin)