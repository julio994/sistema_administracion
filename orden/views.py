from django.views.generic import DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

from .models import Orden
from .forms import OrdenProductoForm


class MyOrderView(LoginRequiredMixin, DetailView):
    model = Orden
    template_name = "orden/orden.html"
    context_object_name = "orden"

    def get_object(self, queryset=None):
        return Orden.objects.filter(is_active=True, user=self.request.user).first()


class CreateOrdenProductoView(LoginRequiredMixin, CreateView):
    template_name = "orden/crear_orden.html"
    form_class = OrdenProductoForm
    success_url = reverse_lazy("orden")

    def form_valid(self, form):
        orden, _ = Orden.objects.get_or_create(
            is_active=True,
            user=self.request.user,
        )
        form.instance.orden = orden
        form.instance.quantity = 1
        form.save()
        return super().form_valid(form)