from django import forms
from .models import Cliente

class ClienteForm(forms.Form):
    nombre = forms.CharField(max_length=100, label="Nombre")

    def save(self, commit=True):
        # Este método no debe crear un cliente directamente.  Debe devolver una instancia de Cliente.
        # La vista es responsable de obtener el establecimiento y guardarlo.
        cliente = Cliente(nombre=self.cleaned_data['nombre'])
        if commit:
            cliente.save() # Esto está mal, no debes guardar aquí, la vista lo hace.
        return cliente