from django.contrib import admin
from .models import Receta, RecetaDetalle
from django.forms import inlineformset_factory
from establecimiento.models import Establecimiento

class RecetaDetalleInline(admin.TabularInline):
    model = RecetaDetalle
    extra = 1  # Define cuántos formularios vacíos mostrar por defecto
    # Puedes personalizar los campos que se muestran en la línea
    # raw_id_fields = ('insumo', 'medida') # Útil si tienes muchos insumos o medidas

class RecetaAdmin(admin.ModelAdmin):
    list_display = ('articulo', 'establecimiento') # Campos a mostrar en la lista de recetas
    search_fields = ('articulo__nombre',) # Permite buscar por nombre del artículo
    inlines = [RecetaDetalleInline] # Incluye el inline para los detalles de la receta

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if not request.user.is_superuser:
            # Asume que tienes alguna forma de relacionar el usuario con el establecimiento
            # Esto es un ejemplo, ajusta según tu lógica
            establecimiento = request.user.establecimiento_set.first()
            if establecimiento:
                return qs.filter(establecimiento=establecimiento)
            else:
                return qs.none() # Si no tiene establecimiento, no mostrar nada
        return qs

    def save_model(self, request, obj, form, change):
        if not obj.establecimiento:
            # Asigna el establecimiento al guardar si no se ha asignado
            # Esto también asume una relación entre usuario y establecimiento
            establecimiento = request.user.establecimiento_set.first()
            if establecimiento:
                obj.establecimiento = establecimiento
        super().save_model(request, obj, form, change)

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        if not request.user.is_superuser:
            # Limita las opciones del campo establecimiento si no es superusuario
            establecimiento = request.user.establecimiento_set.first()
            if establecimiento:
                form.base_fields['establecimiento'].queryset = Establecimiento.objects.filter(pk=establecimiento.pk)
                form.base_fields['establecimiento'].initial = establecimiento
                form.base_fields['establecimiento'].widget.attrs['readonly'] = 'readonly'
                form.base_fields['establecimiento'].widget.attrs['style'] = 'pointer-events: none;'
        return form

admin.site.register(Receta, RecetaAdmin)
# No es necesario registrar RecetaDetalle individualmente si se gestiona como inline
# admin.site.register(RecetaDetalle)