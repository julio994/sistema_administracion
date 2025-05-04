from django.shortcuts import render, redirect
from .forms import EstablecimientoForm

def crear_establecimiento(request):
    if request.method == 'POST':
        form = EstablecimientoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_establecimientos')  # Redirige a lista después de guardar
    else:
        form = EstablecimientoForm()
    return render(request, 'establecimiento/crear.html', {'form': form})


def lista_establecimientos(request):
    from .models import Establecimiento
    establecimientos = Establecimiento.objects.all()
    return render(request, 'establecimiento/lista.html', {'establecimientos': establecimientos})
