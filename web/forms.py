from django import forms
from .models import Contacto

class ContactoForm(forms.ModelForm):
    class Meta:
        model = Contacto
        fields = ['nombre', 'correo', 'telefono', 'servicio_interes', 'mensaje']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'w-full bg-gray-800 border border-gray-700 text-white rounded px-4 py-2 focus:outline-none focus:border-blue-500'
            }),
            'correo': forms.EmailInput(attrs={
                'class': 'w-full bg-gray-800 border border-gray-700 text-white rounded px-4 py-2 focus:outline-none focus:border-blue-500'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'w-full bg-gray-800 border border-gray-700 text-white rounded px-4 py-2 focus:outline-none focus:border-blue-500',
                'placeholder': '+569...'
            }),
            'servicio_interes': forms.Select(attrs={
                'class': 'w-full bg-gray-800 border border-gray-700 text-white rounded px-4 py-2 focus:outline-none focus:border-blue-500'
            }),
            'mensaje': forms.Textarea(attrs={
                'class': 'w-full bg-gray-800 border border-gray-700 text-white rounded px-4 py-2 focus:outline-none focus:border-blue-500',
                'rows': 4
            }),
        }
