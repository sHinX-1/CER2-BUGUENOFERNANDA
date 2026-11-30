from django.shortcuts import render, redirect
from .models import Mascota, Especie
from .forms import Registro
from rest_framework import viewsets
from .serializers import MascotaSerializer, EspecieSerializer
from django.contrib import messages

# Create your views here.
# INICIO, SOBRE NOSOTROS, MASCOTAS Y REGISTRO

def inicio(request):
    return render(request, 'sesion/inicio.html')

def nosotros(request):
    return render(request, 'sesion/nosotros.html')

def mascotas(request):
    lista_mascotas = Mascota.objects.all()
    especies = Especie.objects.all()

    especie_seleccionada = request.GET.get('especie')

    if especie_seleccionada:
        lista_mascotas = lista_mascotas.filter(especie__nombre=especie_seleccionada)

    return render(request, 'sesion/mascotas.html', {
        'mascotas': lista_mascotas,
        'especies': especies,
        'especie_seleccionada': especie_seleccionada})

def registro(request):
    if request.method == 'POST':
        form = Registro(request.POST)

        if form.is_valid():
            usuario = form.save()
            usuario.is_staff = False
            usuario.is_superuser = False
            messages.success(request,'¡Tu cuenta de adoptante ha sido creada exitosamente!')

            return redirect('inicio')

            

    else:
        form = Registro()

    return render(request, 'sesion/registro.html', {'form': form})


class MascotaViewSet(viewsets.ModelViewSet):
    queryset = Mascota.objects.all()
    serializer_class = MascotaSerializer


class EspecieViewSet(viewsets.ModelViewSet):
    queryset = Especie.objects.all()
    serializer_class = EspecieSerializer
