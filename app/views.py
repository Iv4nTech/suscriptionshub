from django.shortcuts import render, redirect, get_object_or_404
from .forms import SuscripcionesForm
from .models import Suscripcion

def nueva_suscripcion(request):
    if request.method == 'POST':
        form = SuscripcionesForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('nueva_suscripcion')
    else:
        form = SuscripcionesForm()


    suscripciones = Suscripcion.objects.all().order_by('-coste')

    total = 0
    for sub in suscripciones:
        total += sub.coste_mensual()

    return render(request, 'app/nueva_suscripcion.html', {'form':form, 'suscripciones':suscripciones, 'total_mensual':total})
        
def editar_suscripcion(request, pk):

    sub = get_object_or_404(Suscripcion, pk=pk)

    if request.method == 'POST':
        form = SuscripcionesForm(request.POST, instance=sub)

        if form.is_valid():
            form.save()
            return redirect('nueva_suscripcion')
    else:
        form = SuscripcionesForm(instance=sub)

    return render(request, 'app/editar_suscripcion.html', {'form':form})

def eliminar_suscripcion(request, pk):
   sub = get_object_or_404(Suscripcion, pk=pk)

   if request.method == 'POST':
       sub.delete()
       return redirect('nueva_suscripcion')
   else:
       return render(request, 'app/eliminar_suscripcion.html', {'nombre':sub.nombre}) 