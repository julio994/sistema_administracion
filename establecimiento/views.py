from django.shortcuts import render, redirect
from .models import Establecimiento
from .forms import EstablecimientoForm
from django.shortcuts import get_object_or_404

def crear_establecimiento(request):
    if request.method == 'POST':
        form = EstablecimientoForm(request.POST, request.FILES)  # <- Agregado request.FILES
        if form.is_valid():
            form.save()
            return redirect('lista_establecimientos')
    else:
        form = EstablecimientoForm()
    return render(request, 'establecimiento/crear.html', {'form': form})

def lista_establecimientos(request):
    from .models import Establecimiento
    establecimientos = Establecimiento.objects.all()
    return render(request, 'establecimiento/lista.html', {'establecimientos': establecimientos})


def editar_establecimiento(request, pk):
    establecimiento = get_object_or_404(Establecimiento, pk=pk)
    if request.method == 'POST':
        form = EstablecimientoForm(request.POST, request.FILES, instance=establecimiento)
        if form.is_valid():
            form.save()
            return redirect('lista_establecimientos')
    else:
        form = EstablecimientoForm(instance=establecimiento)
    return render(request, 'establecimiento/editar.html', {'form': form, 'establecimiento': establecimiento})
