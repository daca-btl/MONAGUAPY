from django.shortcuts import render


def inicio(request): 
    nombre = 'DAYANITA'
    context = {
        'nombre': nombre,
        'titulo': 'Inicio',
    }
    return render(request, 'index.html', context)