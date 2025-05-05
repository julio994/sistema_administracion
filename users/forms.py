# users/forms.py
from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from establecimiento.models import Establecimiento
from .models import PerfilUsuario  # Asegúrate de tener este modelo creado

# FORMULARIO DE LOGIN
class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-input w-full rounded-lg p-2',
            'placeholder': 'Enter your username'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-input w-full rounded-lg p-2',
            'placeholder': 'Enter your password'
        })
    )

# FORMULARIO DE REGISTRO PERSONALIZADO
class CustomUserCreationForm(UserCreationForm):
    establecimiento = forms.ModelChoiceField(queryset=Establecimiento.objects.all(), required=False)

    class Meta:
        model = User
        fields = ('username', 'password1', 'password2', 'establecimiento')

    
    def save(self, commit=True):
        user = super().save(commit)
        establecimiento = self.cleaned_data.get('establecimiento')
        if commit:
            perfil, created = PerfilUsuario.objects.get_or_create(user=user)
            if establecimiento:
                perfil.establecimiento = establecimiento
                perfil.save()
        return user
