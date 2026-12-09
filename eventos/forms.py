from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone

from .models import Evento, RegistroEvento, Usuario


class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nombre', 'correo', 'telefono']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Nombre completo'}),
            'correo': forms.EmailInput(attrs={'placeholder': 'correo@ejemplo.com'}),
            'telefono': forms.TextInput(attrs={'placeholder': '999 999 999'}),
        }


class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = [
            'nombre',
            'descripcion',
            'fecha',
            'hora',
            'lugar',
            'capacidad',
            'organizador',
        ]
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),
            'hora': forms.TimeInput(attrs={'type': 'time'}),
            'descripcion': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_capacidad(self):
        capacidad = self.cleaned_data['capacidad']
        if capacidad <= 0:
            raise ValidationError('La capacidad debe ser mayor que cero.')
        return capacidad


class RegistroEventoForm(forms.ModelForm):
    class Meta:
        model = RegistroEvento
        fields = ['usuario', 'evento', 'estado']

    def clean(self):
        cleaned_data = super().clean()
        usuario = cleaned_data.get('usuario')
        evento = cleaned_data.get('evento')
        estado = cleaned_data.get('estado')

        if not usuario or not evento:
            return cleaned_data

        if evento.fecha < timezone.localdate():
            raise ValidationError('No se puede registrar en un evento cuya fecha ya pasó.')

        registros_activos = evento.registros.exclude(estado='cancelado')
        if self.instance.pk:
            registros_activos = registros_activos.exclude(pk=self.instance.pk)

        if estado != 'cancelado' and registros_activos.count() >= evento.capacidad:
            raise ValidationError(
                f'El evento "{evento.nombre}" ya alcanzó su capacidad máxima '
                f'({evento.capacidad} personas).'
            )

        duplicado = RegistroEvento.objects.filter(usuario=usuario, evento=evento)
        if self.instance.pk:
            duplicado = duplicado.exclude(pk=self.instance.pk)
        if duplicado.exists():
            raise ValidationError('Este usuario ya está registrado en el evento seleccionado.')

        return cleaned_data
