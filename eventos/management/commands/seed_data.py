from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from eventos.models import Evento, RegistroEvento, Usuario


class Command(BaseCommand):
    help = 'Carga datos de ejemplo para el sistema de gestión de eventos.'

    def handle(self, *args, **options):
        hoy = timezone.localdate()

        usuarios = {}
        datos_usuarios = [
            ('Ana Torres', 'ana.torres@tecsup.edu.pe', '987654321'),
            ('Luis Ramírez', 'luis.ramirez@tecsup.edu.pe', '987654322'),
            ('María Fernández', 'maria.fernandez@tecsup.edu.pe', '987654323'),
            ('Carlos Mendoza', 'carlos.mendoza@tecsup.edu.pe', '987654324'),
            ('Lucía Rojas', 'lucia.rojas@tecsup.edu.pe', '987654325'),
            ('Jorge Salazar', 'jorge.salazar@tecsup.edu.pe', '987654326'),
            ('Pedro Quispe', 'pedro.quispe@tecsup.edu.pe', '987654327'),
        ]
        for nombre, correo, telefono in datos_usuarios:
            usuario, _ = Usuario.objects.get_or_create(
                correo=correo,
                defaults={'nombre': nombre, 'telefono': telefono},
            )
            usuarios[nombre] = usuario

        eventos = {}
        datos_eventos = [
            {
                'nombre': 'Taller de Django ORM',
                'descripcion': 'Taller práctico para aprender consultas avanzadas con el ORM de Django.',
                'fecha': hoy + timedelta(days=5),
                'hora': '09:00',
                'lugar': 'Laboratorio de Cómputo A',
                'capacidad': 3,
                'organizador': usuarios['Ana Torres'],
            },
            {
                'nombre': 'Conferencia de Inteligencia Artificial',
                'descripcion': 'Tendencias actuales de la IA y su aplicación en la industria.',
                'fecha': hoy + timedelta(days=12),
                'hora': '10:30',
                'lugar': 'Auditorio Principal',
                'capacidad': 50,
                'organizador': usuarios['Luis Ramírez'],
            },
            {
                'nombre': 'Hackatón de Innovación',
                'descripcion': 'Equipos multidisciplinarios crean prototipos tecnológicos en 24 horas.',
                'fecha': hoy + timedelta(days=20),
                'hora': '08:00',
                'lugar': 'Laboratorio de Innovación',
                'capacidad': 30,
                'organizador': usuarios['María Fernández'],
            },
            {
                'nombre': 'Seminario de Ciberseguridad',
                'descripcion': 'Buenas prácticas para proteger aplicaciones web y datos empresariales.',
                'fecha': hoy + timedelta(days=2),
                'hora': '15:00',
                'lugar': 'Auditorio 2',
                'capacidad': 40,
                'organizador': usuarios['Carlos Mendoza'],
            },
            {
                'nombre': 'Feria de Emprendimiento',
                'descripcion': 'Exposición de proyectos y startups de estudiantes y egresados.',
                'fecha': hoy + timedelta(days=25),
                'hora': '11:00',
                'lugar': 'Patio Central',
                'capacidad': 100,
                'organizador': usuarios['Ana Torres'],
            },
            {
                'nombre': 'Taller de Liderazgo',
                'descripcion': 'Taller vivencial sobre comunicación, trabajo en equipo y liderazgo.',
                'fecha': hoy + timedelta(days=8),
                'hora': '14:00',
                'lugar': 'Sala de Conferencias',
                'capacidad': 25,
                'organizador': usuarios['Lucía Rojas'],
            },
            {
                'nombre': 'Reunión de Egresados',
                'descripcion': 'Encuentro de egresados para compartir experiencias profesionales.',
                'fecha': hoy - timedelta(days=2),
                'hora': '18:00',
                'lugar': 'Auditorio Principal',
                'capacidad': 80,
                'organizador': usuarios['Luis Ramírez'],
            },
            {
                'nombre': 'Conferencia de Transformación Digital',
                'descripcion': 'Casos de éxito de transformación digital en empresas peruanas.',
                'fecha': hoy + timedelta(days=40),
                'hora': '09:30',
                'lugar': 'Auditorio Principal',
                'capacidad': 60,
                'organizador': usuarios['Carlos Mendoza'],
            },
        ]

        for datos in datos_eventos:
            evento, _ = Evento.objects.get_or_create(
                nombre=datos['nombre'],
                defaults=datos,
            )
            eventos[datos['nombre']] = evento

        inscripciones = [
            ('Ana Torres', 'Taller de Django ORM', 'confirmado'),
            ('Luis Ramírez', 'Taller de Django ORM', 'confirmado'),
            ('María Fernández', 'Taller de Django ORM', 'confirmado'),
            ('Ana Torres', 'Conferencia de Inteligencia Artificial', 'confirmado'),
            ('Carlos Mendoza', 'Conferencia de Inteligencia Artificial', 'confirmado'),
            ('Lucía Rojas', 'Conferencia de Inteligencia Artificial', 'confirmado'),
            ('Jorge Salazar', 'Conferencia de Inteligencia Artificial', 'confirmado'),
            ('Luis Ramírez', 'Hackatón de Innovación', 'confirmado'),
            ('María Fernández', 'Hackatón de Innovación', 'confirmado'),
            ('Carlos Mendoza', 'Hackatón de Innovación', 'confirmado'),
            ('Ana Torres', 'Hackatón de Innovación', 'confirmado'),
            ('Lucía Rojas', 'Hackatón de Innovación', 'confirmado'),
            ('Ana Torres', 'Seminario de Ciberseguridad', 'confirmado'),
            ('Jorge Salazar', 'Seminario de Ciberseguridad', 'confirmado'),
            ('María Fernández', 'Feria de Emprendimiento', 'confirmado'),
            ('Lucía Rojas', 'Feria de Emprendimiento', 'confirmado'),
            ('Carlos Mendoza', 'Feria de Emprendimiento', 'confirmado'),
            ('Jorge Salazar', 'Feria de Emprendimiento', 'cancelado'),
            ('Ana Torres', 'Taller de Liderazgo', 'confirmado'),
            ('Luis Ramírez', 'Taller de Liderazgo', 'confirmado'),
            ('María Fernández', 'Taller de Liderazgo', 'confirmado'),
            ('Carlos Mendoza', 'Taller de Liderazgo', 'confirmado'),
            ('Lucía Rojas', 'Taller de Liderazgo', 'confirmado'),
            ('Jorge Salazar', 'Taller de Liderazgo', 'confirmado'),
            ('Luis Ramírez', 'Reunión de Egresados', 'confirmado'),
            ('Carlos Mendoza', 'Reunión de Egresados', 'confirmado'),
            ('Ana Torres', 'Conferencia de Transformación Digital', 'confirmado'),
            ('María Fernández', 'Conferencia de Transformación Digital', 'confirmado'),
        ]

        for nombre_usuario, nombre_evento, estado in inscripciones:
            RegistroEvento.objects.get_or_create(
                usuario=usuarios[nombre_usuario],
                evento=eventos[nombre_evento],
                defaults={'estado': estado},
            )

        self.stdout.write(
            self.style.SUCCESS(
                f'Datos cargados: {Usuario.objects.count()} usuarios, '
                f'{Evento.objects.count()} eventos y '
                f'{RegistroEvento.objects.count()} inscripciones.'
            )
        )
