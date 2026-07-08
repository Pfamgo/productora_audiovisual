import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from web.models import Servicio

servicios_data = [
    {
        'nombre': 'ARRIENDO',
        'descripcion': 'Ofrecemos arriendo de equipos audiovisuales de última generación: cámaras profesionales, trípodes, iluminación, lentes y accesorios para producción audiovisual. Equipos calibrados y con mantención certificada.',
        'icono_svg': '<svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path></svg>',
    },
    {
        'nombre': 'AUDIO',
        'descripcion': 'Sistemas de audio profesional para eventos corporativos, conciertos y producciones en vivo. Contamos con micrófonos inalámbricos, consolas digitales, monitores de escenario y sistemas de refuerzo sonoro.',
        'icono_svg': '<svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.536 8.464a5 5 0 010 7.072m2.828-9.9a9 9 0 010 12.728M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z"></path></svg>',
    },
    {
        'nombre': 'CCTV',
        'descripcion': 'Grabación profesional de eventos mediante circuito cerrado de televisión. Cobertura multicámara, grabación en alta definición y producción en tiempo real para seminarios, conferencias y celebraciones.',
        'icono_svg': '<svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z"></path></svg>',
    },
    {
        'nombre': 'STREAMING',
        'descripcion': 'Transmisión en vivo vía streaming con integración de CCTV. Multipista, conmutación en directo y entrega a plataformas como YouTube, Facebook, Twitch o servidor propio con baja latencia.',
        'icono_svg': '<svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 14v3m4-3v3m4-3v3M3 21h18M3 10h18M3 7l9-4 9 4M3 10v11m18-11v11"></path></svg>',
    },
    {
        'nombre': 'PANTALLAS_LED',
        'descripcion': 'Arriendo de pantallas LED para eventos corporativos, conciertos, ferias y producciones en vivo. Resolución Full HD y 4K, configuración modular, brillo ajustable y control de contenido en tiempo real.',
        'icono_svg': '<svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path></svg>',
    },
    {
        'nombre': 'VIDEO_TV',
        'descripcion': 'Producción de video profesional para televisión, spots publicitarios, contenido corporativo y transmisiones en vivo. Cobertura multicámara, edición no lineal, postproducción y entrega en formatos broadcast.',
        'icono_svg': '<svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 10l4.553-2.276A1 1 0 0121 8.618v6.764a1 1 0 01-1.447.894L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z"></path></svg>',
    },
]

for data in servicios_data:
    Servicio.objects.get_or_create(nombre=data['nombre'], defaults=data)

print("Servicios base creados exitosamente.")
