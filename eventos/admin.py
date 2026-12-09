from django.contrib import admin

from .models import Evento, RegistroEvento, Usuario


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'correo', 'telefono', 'fecha_registro')
    search_fields = ('nombre', 'correo')
    list_filter = ('fecha_registro',)


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'fecha', 'hora', 'lugar', 'capacidad', 'organizador')
    search_fields = ('nombre', 'lugar', 'organizador__nombre')
    list_filter = ('fecha', 'lugar')
    date_hierarchy = 'fecha'


@admin.register(RegistroEvento)
class RegistroEventoAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'evento', 'estado', 'fecha_registro')
    search_fields = ('usuario__nombre', 'evento__nombre')
    list_filter = ('estado', 'evento')
