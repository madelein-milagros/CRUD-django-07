from django.shortcuts import render, redirect, get_object_or_404
from .models import Evento, RegistroEvento
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from datetime import datetime

def lista_eventos(request):
    eventos = Evento.objects.all()
    return render(request, 'eventos/lista.html', {'eventos': eventos})

@login_required
def registrar_en_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    RegistroEvento.objects.get_or_create(evento=evento, usuario=request.user)
    messages.success(request, "¡Te registraste en el evento!")
    return redirect('lista_eventos')

@login_required
def crear_evento(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        descripcion = request.POST['descripcion']
        fecha_str = request.POST['fecha']  # Ej: "2024-06-15T10:00"
        from datetime import datetime
        fecha = datetime.fromisoformat(fecha_str)
        Evento.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            fecha=fecha,
            organizador=request.user
        )
        messages.success(request, "Evento creado correctamente")
        return redirect('lista_eventos')
    return render(request, 'eventos/crear.html')

@login_required
def editar_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    if request.method == 'POST':
        evento.nombre = request.POST['nombre']
        evento.descripcion = request.POST['descripcion']
        evento.fecha = datetime.fromisoformat(request.POST['fecha'])
        evento.save()
        messages.success(request, "Evento actualizado")
        return redirect('lista_eventos')
    return render(request, 'eventos/editar.html', {'evento': evento})

@login_required
def eliminar_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    if request.method == 'POST':
        evento.delete()
        messages.success(request, "Evento eliminado")
        return redirect('lista_eventos')
    return render(request, 'eventos/eliminar.html', {'evento': evento})