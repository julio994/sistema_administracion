from django.contrib import admin
from .models import Compra, CompraInsumo


class CompraInsumoInlineAdmin(admin.TabularInline):
    model = CompraInsumo
    extra = 0


class CompraAdmin(admin.ModelAdmin):
    model = Compra
    inlines = [CompraInsumoInlineAdmin]


admin.site.register(Compra, CompraAdmin)