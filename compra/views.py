from django.views.generic import DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

from .models import Compra
from .forms import CompraInsumoForm


class CompraView(LoginRequiredMixin, DetailView):
    model = Compra
    template_name = "compra/compra.html"
    context_object_name = "compra"

    def get_object(self, queryset=None):
        return Compra.objects.filter(is_active=True, user=self.request.user).first()


class CreateCompraInsumoView(LoginRequiredMixin, CreateView):
    template_name = "compra/crear_compra.html"
    form_class = CompraInsumoForm
    success_url = reverse_lazy("compra")

    def form_valid(self, form):
        compra, _ = Compra.objects.get_or_create(
            is_active=True,
            user=self.request.user,
        )
        form.instance.compra = compra
        form.instance.quantity = 1
        form.save()
        return super().form_valid(form)