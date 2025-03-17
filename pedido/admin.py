from django.contrib import admin
from .models import Pedido, PedidoArticulo


class PedidoArticuloInlineAdmin(admin.TabularInline):
    model = PedidoArticulo
    extra = 0


class PedidoAdmin(admin.ModelAdmin):
    model = Pedido
    inlines = [PedidoArticuloInlineAdmin]


admin.site.register(Pedido, PedidoAdmin)