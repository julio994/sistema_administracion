from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.views import generic
from django.urls import reverse_lazy
from .forms import LoginForm, CustomUserCreationForm



class RegisterView(generic.CreateView):
    form_class = CustomUserCreationForm  # Usa el formulario personalizado
    template_name = "users/register.html"
    success_url = reverse_lazy("login")

class CustomLoginView(LoginView):
    template_name = 'users/login.html'
    authentication_form = LoginForm
    success_url = reverse_lazy("crear_pedido")