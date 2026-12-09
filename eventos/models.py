from django.db import models


class Usuario(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15, blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nombre']
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return self.nombre


class Evento(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    fecha = models.DateField()
    hora = models.TimeField()
    lugar = models.CharField(max_length=150)
    capacidad = models.PositiveIntegerField(default=50)
    organizador = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='eventos_organizados',
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['fecha', 'hora']
        verbose_name = 'Evento'
        verbose_name_plural = 'Eventos'

    def __str__(self):
        return self.nombre

    @property
    def total_registrados(self):
        return self.registros.count()

    @property
    def cupos_disponibles(self):
        return max(self.capacidad - self.total_registrados, 0)

    @property
    def esta_lleno(self):
        return self.total_registrados >= self.capacidad


class RegistroEvento(models.Model):
    ESTADOS = [
        ('confirmado', 'Confirmado'),
        ('pendiente', 'Pendiente'),
        ('cancelado', 'Cancelado'),
    ]

    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='registros',
    )
    evento = models.ForeignKey(
        Evento,
        on_delete=models.CASCADE,
        related_name='registros',
    )
    fecha_registro = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=12, choices=ESTADOS, default='confirmado')

    class Meta:
        ordering = ['-fecha_registro']
        constraints = [
            models.UniqueConstraint(
                fields=['usuario', 'evento'],
                name='registro_unico_por_usuario_evento',
            )
        ]
        verbose_name = 'Registro de evento'
        verbose_name_plural = 'Registros de eventos'

    def __str__(self):
        return f'{self.usuario} - {self.evento}'
