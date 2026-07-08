from django.shortcuts import render, redirect
from .models import Servicio
from .forms import ContactoForm

def home_view(request):
    empresa_info = {
        'mision': 'Proveer soluciones audiovisuales e integraciones tecnológicas de vanguardia, asegurando transmisiones impecables y arriendos de alta fidelidad para el éxito de cada evento.',
        'vision': 'Ser la productora audiovisual líder en la región, reconocida por nuestra confiabilidad técnica en transmisiones en vivo y soporte de audio/video profesional.'
    }

    servicios = Servicio.objects.filter(activo=True)

    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contacto_exito')
    else:
        form = ContactoForm()

    context = {
        'empresa': empresa_info,
        'servicios': servicios,
        'form': form
    }
    return render(request, 'web/home.html', context)


def contacto_exito_view(request):
    return render(request, 'web/contacto_exito.html')
