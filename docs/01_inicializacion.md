# Inicialización del Proyecto - Web Productora Audiovisual

## Pasos Ejecutados
1. **Entorno Virtual e Instalación**:
   - Creación de entorno con `python -m venv venv`.
   - Instalación de Django 6.0: `pip install django==6.0.0`.
2. **Estructura Django**:
   - `django-admin startproject core .`
   - `python manage.py startapp web`
3. **Configuración de Modelos**:
   - Se crearon los modelos `Servicio` y `Contacto` para manejar las cotizaciones técnicas y las categorías solicitadas de CCTV, Audio, Streaming y Arriendo.
4. **Interfaz UI**:
   - Configurado Tailwind CSS a través de CDN en `base.html` optimizando el tiempo de carga y manteniendo un estilo Dark Mode profesional.
