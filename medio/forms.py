from django import forms
from .models import Medio

class MedioForm(forms.ModelForm):
    class Meta:
        model = Medio
        fields = ['nombre', 'descripcion']  # o '__all__' si quieres todos los campos

    def save(self, commit=True):  # para que funcione form.save(commit=False)
        instance = super().save(commit=False)
        if commit:
            instance.save()
        return instance
