from django import forms
from .models import Medida

class MedidaForm(forms.ModelForm):
    class Meta:
        model = Medida
        fields = ['medida', 'descripcion']  # o usa '__all__'

    def save(self, commit=True):  # Acepta el argumento 'commit'
        instance = super().save(commit=False)
        if commit:
            instance.save()
        return instance
