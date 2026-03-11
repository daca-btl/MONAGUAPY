from django.shortcuts import render

def destinos_view(request):
    context = {
        'titulo': 'Nuestros Destinos'
    }
    return render(request, 'destinos.html', context)
