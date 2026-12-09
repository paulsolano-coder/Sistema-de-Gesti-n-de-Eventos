from django.contrib import messages
from django.db.models import Avg, Count, F, Q
from django.shortcuts import render
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .forms import EventoForm, RegistroEventoForm, UsuarioForm
from .models import Evento, RegistroEvento, Usuario


def inicio(request):
    hoy = timezone.localdate()

    eventos_mes = Evento.objects.filter(fecha__year=hoy.year, fecha__month=hoy.month)
    proximos_eventos = (
        Evento.objects.filter(fecha__gte=hoy)
        .select_related('organizador')
        .annotate(total_registros=Count('registros'))
        .order_by('fecha', 'hora')[:5]
    )
    usuarios_activos = (
        Usuario.objects.annotate(total_registros=Count('registros'))
        .order_by('-total_registros', 'nombre')[:5]
    )
    eventos_populares = (
        Evento.objects.annotate(total_registros=Count('registros'))
        .order_by('-total_registros', 'nombre')[:5]
    )

    contexto = {
        'total_eventos': Evento.objects.count(),
        'total_usuarios': Usuario.objects.count(),
        'total_registros': RegistroEvento.objects.exclude(estado='cancelado').count(),
        'eventos_mes': eventos_mes.count(),
        'proximos_eventos': proximos_eventos,
        'usuarios_activos': usuarios_activos,
        'eventos_populares': eventos_populares,
        'hoy': hoy,
    }
    return render(request, 'eventos/inicio.html', contexto)


def reportes(request):
    hoy = timezone.localdate()
    evento_id = request.GET.get('evento')

    eventos = Evento.objects.select_related('organizador')
    evento_seleccionado = None
    if evento_id:
        evento_seleccionado = (
            eventos.annotate(total_registros=Count('registros'))
            .filter(pk=evento_id)
            .first()
        )

    eventos_mes = eventos.filter(fecha__year=hoy.year, fecha__month=hoy.month)
    usuarios_activos = (
        Usuario.objects.annotate(total_registros=Count('registros'))
        .order_by('-total_registros', 'nombre')
    )
    eventos_por_usuario = (
        Usuario.objects.annotate(total_eventos=Count('eventos_organizados'))
        .filter(total_eventos__gt=0)
        .order_by('-total_eventos', 'nombre')
    )
    eventos_con_registros = (
        eventos.annotate(total_registros=Count('registros'))
        .order_by('-total_registros', 'nombre')
    )
    eventos_llenos = eventos_con_registros.filter(total_registros__gte=F('capacidad'))
    usuarios_sin_registros = Usuario.objects.filter(registros__isnull=True)
    eventos_taller = eventos.filter(
        Q(nombre__icontains='taller') | Q(descripcion__icontains='taller')
    )
    promedio_registros = (
        eventos.annotate(total_registros=Count('registros')).aggregate(
            promedio=Avg('total_registros')
        )['promedio']
        or 0
    )

    contexto = {
        'hoy': hoy,
        'eventos': eventos.order_by('nombre'),
        'evento_seleccionado': evento_seleccionado,
        'eventos_mes': eventos_mes,
        'total_eventos_mes': eventos_mes.count(),
        'usuarios_activos': usuarios_activos,
        'eventos_por_usuario': eventos_por_usuario,
        'eventos_con_registros': eventos_con_registros,
        'eventos_llenos': eventos_llenos,
        'usuarios_sin_registros': usuarios_sin_registros,
        'eventos_taller': eventos_taller,
        'promedio_registros': promedio_registros,
    }
    return render(request, 'eventos/reportes.html', contexto)


class EventoListView(ListView):
    model = Evento
    template_name = 'eventos/evento_list.html'
    context_object_name = 'eventos'
    paginate_by = 10

    def get_queryset(self):
        queryset = (
            Evento.objects.select_related('organizador')
            .annotate(total_registros=Count('registros'))
            .order_by('fecha', 'hora')
        )
        busqueda = self.request.GET.get('q', '').strip()
        if busqueda:
            queryset = queryset.filter(
                Q(nombre__icontains=busqueda)
                | Q(descripcion__icontains=busqueda)
                | Q(lugar__icontains=busqueda)
                | Q(organizador__nombre__icontains=busqueda)
            )
        return queryset

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['busqueda'] = self.request.GET.get('q', '')
        return contexto


class EventoDetailView(DetailView):
    model = Evento
    template_name = 'eventos/evento_detail.html'
    context_object_name = 'evento'

    def get_queryset(self):
        return Evento.objects.select_related('organizador').annotate(
            total_registros=Count('registros')
        )

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['registros'] = self.object.registros.select_related('usuario').all()
        contexto['cupos_disponibles'] = max(
            self.object.capacidad - self.object.total_registros, 0
        )
        return contexto


class EventoCreateView(CreateView):
    model = Evento
    form_class = EventoForm
    template_name = 'eventos/evento_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'El evento se registró correctamente.')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('evento_detail', kwargs={'pk': self.object.pk})


class EventoUpdateView(UpdateView):
    model = Evento
    form_class = EventoForm
    template_name = 'eventos/evento_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'El evento se actualizó correctamente.')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('evento_detail', kwargs={'pk': self.object.pk})


class EventoDeleteView(DeleteView):
    model = Evento
    template_name = 'eventos/evento_confirm_delete.html'
    success_url = reverse_lazy('evento_list')

    def form_valid(self, form):
        messages.success(self.request, 'El evento se eliminó correctamente.')
        return super().form_valid(form)


class UsuarioListView(ListView):
    model = Usuario
    template_name = 'eventos/usuario_list.html'
    context_object_name = 'usuarios'
    paginate_by = 10

    def get_queryset(self):
        queryset = Usuario.objects.annotate(total_registros=Count('registros'))
        busqueda = self.request.GET.get('q', '').strip()
        if busqueda:
            queryset = queryset.filter(
                Q(nombre__icontains=busqueda) | Q(correo__icontains=busqueda)
            )
        return queryset.order_by('nombre')

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['busqueda'] = self.request.GET.get('q', '')
        return contexto


class UsuarioCreateView(CreateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'eventos/usuario_form.html'
    success_url = reverse_lazy('usuario_list')

    def form_valid(self, form):
        messages.success(self.request, 'El usuario se registró correctamente.')
        return super().form_valid(form)


class UsuarioUpdateView(UpdateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'eventos/usuario_form.html'
    success_url = reverse_lazy('usuario_list')

    def form_valid(self, form):
        messages.success(self.request, 'El usuario se actualizó correctamente.')
        return super().form_valid(form)


class UsuarioDeleteView(DeleteView):
    model = Usuario
    template_name = 'eventos/usuario_confirm_delete.html'
    success_url = reverse_lazy('usuario_list')

    def form_valid(self, form):
        messages.success(self.request, 'El usuario se eliminó correctamente.')
        return super().form_valid(form)


class RegistroListView(ListView):
    model = RegistroEvento
    template_name = 'eventos/registro_list.html'
    context_object_name = 'registros'
    paginate_by = 10

    def get_queryset(self):
        return RegistroEvento.objects.select_related('usuario', 'evento').all()


class RegistroCreateView(CreateView):
    model = RegistroEvento
    form_class = RegistroEventoForm
    template_name = 'eventos/registro_form.html'
    success_url = reverse_lazy('registro_list')

    def form_valid(self, form):
        messages.success(self.request, 'El registro se creó correctamente.')
        return super().form_valid(form)


class RegistroUpdateView(UpdateView):
    model = RegistroEvento
    form_class = RegistroEventoForm
    template_name = 'eventos/registro_form.html'
    success_url = reverse_lazy('registro_list')

    def form_valid(self, form):
        messages.success(self.request, 'El registro se actualizó correctamente.')
        return super().form_valid(form)


class RegistroDeleteView(DeleteView):
    model = RegistroEvento
    template_name = 'eventos/registro_confirm_delete.html'
    success_url = reverse_lazy('registro_list')

    def form_valid(self, form):
        messages.success(self.request, 'El registro se eliminó correctamente.')
        return super().form_valid(form)
