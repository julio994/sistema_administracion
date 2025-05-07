
from django.shortcuts import render
from django.views import generic
from django.urls import reverse_lazy
from .models import Cliente
from .forms import ClienteForm
from rest_framework.response import Response
from establecimiento.mixins import obtener_establecimiento_desde_sesion
from django.http import Http404

class ClienteFormView(generic.FormView):
    template_name = "cliente/crear_cliente.html"
    form_class = ClienteForm
    success_url = reverse_lazy('lista_clientes') # Cambiado para usar el nombre correcto de la URL.

    def form_valid(self, form):
        try:
            establecimiento = obtener_establecimiento_desde_sesion(self.request)
        except Http404 as e:
            # Log the error or handle it as appropriate for your application
            print(f"Error al obtener el establecimiento: {e}")
            # Puedes redirigir a una página de error o mostrar un mensaje al usuario
            return render(self.request, 'error.html', {'mensaje': 'No se pudo obtener el establecimiento. Por favor, asegúrese de que ha seleccionado un establecimiento.'})

        cliente = form.save(commit=False)
        cliente.establecimiento = establecimiento
        cliente.save()
        return super().form_valid(form)  # Llama al método de la superclase para manejar la redirección

    def form_invalid(self, form):
        # Esto es importante para mostrar los errores del formulario al usuario.
        return render(self.request, self.template_name, {'form': form})
    
class ClienteListView(generic.ListView):
    model = Cliente
    template_name = "cliente/lista_cliente.html"
    context_object_name = 'clientes'

    def get_queryset(self):
        try:
            establecimiento = obtener_establecimiento_desde_sesion(self.request)
        except Http404 as e:
            # En lugar de elevar Http404, que podría detener el proceso,
            # devolvemos un queryset vacío y mostramos un mensaje en la plantilla.
            print(f"Error al obtener el establecimiento: {e}")
            return Cliente.objects.none()

        # Filtra los clientes por el establecimiento.
        return Cliente.objects.filter(establecimiento=establecimiento)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Añade información sobre el establecimiento al contexto para mostrarlo en la plantilla.
        try:
            establecimiento = obtener_establecimiento_desde_sesion(self.request)
            context['establecimiento'] = establecimiento
        except Http404:
            context['establecimiento'] = None  # O algún valor por defecto
        return context