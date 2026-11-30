from django.shortcuts import render, redirect, get_object_or_404
from .models import Mascota, Especie
from .forms import Registro
from rest_framework import viewsets
from .serializers import MascotaSerializer, EspecieSerializer
import requests
from django.conf import settings


def obtener_informacion_raza(nombre_raza, especie):

    especie = especie.lower().strip()

    if especie == "perro":
        url = "https://api.thedogapi.com/v1/breeds/search"
        api_key = settings.DOG_API_KEY

    elif especie == "gato":
        url = "https://api.thecatapi.com/v1/breeds/search"
        api_key = settings.CAT_API_KEY

    else:
        return None

    try:
        respuesta = requests.get(
            url,
            params={"q": nombre_raza},
            headers={"x-api-key": api_key},
            timeout=10
        )

        respuesta.raise_for_status()

        razas = respuesta.json()

        for raza in razas:
            if raza["name"].lower() == nombre_raza.lower():
                return raza

        return None

    except requests.RequestException as e:
        print("Error al consultar la API:", e)
        return None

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
            return redirect('inicio')
    else:
        form = Registro()

    return render(request, 'sesion/registro.html', {'form': form})

def detalle(request, id):
    mascota = get_object_or_404(Mascota, id=id)

    informacion_raza = None

    if mascota.especie.nombre.lower() in ["perro", "gato"]:
        informacion_raza = obtener_informacion_raza(
            mascota.raza,
            mascota.especie.nombre
        )

    return render(request, 'sesion/detalle.html', {
        'mascota': mascota,
        'informacion_raza': informacion_raza
    })

def favoritos(request):
    return render(request, 'sesion/favoritos.html')


class MascotaViewSet(viewsets.ModelViewSet):
    queryset = Mascota.objects.all()
    serializer_class = MascotaSerializer


class EspecieViewSet(viewsets.ModelViewSet):
    queryset = Especie.objects.all()
    serializer_class = EspecieSerializer
