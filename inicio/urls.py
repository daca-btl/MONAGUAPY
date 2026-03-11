from django.urls import path
from inicio.views import * # Esto trae la función 'inicio' desde views.py

urlpatterns = [
    # Al poner 'inicio' aquí, Django lo busca en lo que importaste arriba
    path('', inicio, name='inicio'),
]














