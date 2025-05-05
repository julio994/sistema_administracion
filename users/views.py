from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.views import generic
from django.urls import reverse_lazy
from .forms import LoginForm, CustomUserCreationForm
from users.models import PerfilUsuario
from establecimiento.models import Establecimiento



class RegisterView(generic.CreateView):
    form_class = CustomUserCreationForm  # Usa el formulario personalizado
    template_name = "users/register.html"
    success_url = reverse_lazy("login")

class CustomLoginView(LoginView):
    template_name = 'users/login.html'
    authentication_form = LoginForm
    success_url = reverse_lazy("crear_pedido")

    def form_valid(self, form):
        """Cuando el usuario hace login correctamente."""
        # Autenticar al usuario
        response = super().form_valid(form)

        # Obtener perfil y establecimiento
        user = self.request.user
        try:
            perfil = PerfilUsuario.objects.get(user=user)
            if perfil.establecimiento:
                self.request.session["establecimiento_id"] = perfil.establecimiento.id
        except PerfilUsuario.DoesNotExist:
            pass  # Si no tiene perfil, no se guarda nada

        return response
    


def establecimiento_actual(request):
    establecimiento_id = request.session.get("establecimiento_id")
    if establecimiento_id:
        try:
            establecimiento = Establecimiento.objects.get(id=establecimiento_id)
            return {"establecimiento": establecimiento}
        except Establecimiento.DoesNotExist:
            pass
    return {"establecimiento": None}