from django.urls import path

from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('reportes/', views.reportes, name='reportes'),

    path('eventos/', views.EventoListView.as_view(), name='evento_list'),
    path('eventos/nuevo/', views.EventoCreateView.as_view(), name='evento_create'),
    path('eventos/<int:pk>/', views.EventoDetailView.as_view(), name='evento_detail'),
    path('eventos/<int:pk>/editar/', views.EventoUpdateView.as_view(), name='evento_update'),
    path('eventos/<int:pk>/eliminar/', views.EventoDeleteView.as_view(), name='evento_delete'),

    path('usuarios/', views.UsuarioListView.as_view(), name='usuario_list'),
    path('usuarios/nuevo/', views.UsuarioCreateView.as_view(), name='usuario_create'),
    path('usuarios/<int:pk>/editar/', views.UsuarioUpdateView.as_view(), name='usuario_update'),
    path('usuarios/<int:pk>/eliminar/', views.UsuarioDeleteView.as_view(), name='usuario_delete'),

    path('registros/', views.RegistroListView.as_view(), name='registro_list'),
    path('registros/nuevo/', views.RegistroCreateView.as_view(), name='registro_create'),
    path('registros/<int:pk>/editar/', views.RegistroUpdateView.as_view(), name='registro_update'),
    path('registros/<int:pk>/eliminar/', views.RegistroDeleteView.as_view(), name='registro_delete'),
]
