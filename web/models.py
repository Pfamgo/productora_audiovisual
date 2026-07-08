from django.db import models

class Servicio(models.Model):
    TITULO_CHOICES = [
        ('ARRIENDO', 'Arriendo de Equipos Audiovisuales'),
        ('AUDIO', 'Sistemas de Audio'),
        ('CCTV', 'Grabación de Eventos en CCTV'),
        ('STREAMING', 'Transmisión vía Streaming con CCTV'),
        ('PANTALLAS_LED', 'Arriendo de Pantallas LED'),
        ('VIDEO_TV', 'Video Producción de TV'),
    ]

    nombre = models.CharField(max_length=100, choices=TITULO_CHOICES, unique=True)
    descripcion = models.TextField(help_text="Descripción detallada del servicio.")
    icono_svg = models.TextField(help_text="Código SVG de Tailwind/Heroicons para el diseño.", blank=True, null=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.get_nombre_display()


class Contacto(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20, blank=True, null=True)
    servicio_interes = models.ForeignKey(Servicio, on_delete=models.SET_NULL, null=True, blank=True)
    mensaje = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Mensaje de {self.nombre} - {self.fecha_creacion.strftime('%d/%m/%Y')}"
