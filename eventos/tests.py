from django.shortcuts import render, redirect
from .models import Evento, RegistroEvento
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def crear_evento(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        desc = request.POST['descripcion']
        fecha = request.POST['fecha']
        Evento.objects.create(
            nombre=nombre,
            descripcion=desc,
            fecha=fecha,
            organizador=request.user
        )
        return redirect('lista_eventos')
    return render(request, 'eventos/crear.html')

def lista_eventos(request):
    eventos = Evento.objects.all()
    return render(request, 'eventos/lista.html', {'eventos': eventos})

@login_required
def registrar_evento(request, evento_id):
    evento = Evento.objects.get(id=evento_id)
    RegistroEvento.objects.get_or_create(evento=evento, usuario=request.user)
    messages.success(request, "¡Te registraste en el evento!")
    return redirect('lista_eventos')