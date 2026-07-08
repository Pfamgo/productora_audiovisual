from django.contrib import admin
from .models import Servicio, Contacto

@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'activo')
    list_filter = ('activo',)
    search_fields = ('nombre',)

@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'correo', 'servicio_interes', 'fecha_creacion')
    list_filter = ('servicio_interes', 'fecha_creacion')
    search_fields = ('nombre', 'correo', 'mensaje')
    readonly_fields = ('fecha_creacion',)
