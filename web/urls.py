from django.urls import path
from .views import home_view, contacto_exito_view

urlpatterns = [
    path('', home_view, name='home'),
    path('contacto/exito/', contacto_exito_view, name='contacto_exito'),
]
