# Sistema de Gestión de Eventos – Django ORM

<p align="center">
  **Proyecto Integrador | Laboratorio 07 – Actividad 3**
</p>

Sistema web desarrollado con **Python y Django**, que permite gestionar eventos, usuarios e inscripciones mediante operaciones CRUD y consultas avanzadas utilizando Django ORM.

## Descripción del proyecto

El proyecto tiene como finalidad implementar un sistema de gestión de eventos que facilite la administración de actividades, el registro de participantes y el control de inscripciones, incorporando herramientas de consulta y análisis de información mediante el ORM de Django.

## Tecnologías utilizadas

- Python 3.12 o superior.
- Django 6.x.
- SQLite3.
- HTML5.
- CSS3.
- Django ORM.

## Funcionalidades principales

- Registro, edición, consulta y eliminación de usuarios.
- Creación y administración de eventos.
- Gestión de inscripciones.
- Búsqueda de eventos y usuarios.
- Validación de capacidad de eventos.
- Control de fechas y registros duplicados.
- Panel principal con indicadores y estadísticas.
- Reportes utilizando consultas avanzadas del ORM.
- Generación automática de datos de ejemplo.

## Requisitos previos

- Python 3.12 o superior.
- Git.
- Visual Studio Code (recomendado).

## Instalación y ejecución

**1. Clonar el repositorio**

```bash
git clone URL_DE_TU_REPOSITORIO
```

**2. Ingresar a la carpeta del proyecto**

```bash
cd SistemaEventos
```

**3. Crear un entorno virtual**

```bash
python -m venv myvenv
```

**4. Activar el entorno virtual**

En Windows:

```bash
myvenv\Scripts\activate
```

**5. Instalar las dependencias**

```bash
pip install -r requirements.txt
```

**6. Ejecutar las migraciones**

```bash
python manage.py migrate
```

**7. Cargar los datos de ejemplo**

```bash
python manage.py seed_data
```

**8. Iniciar el servidor**

```bash
python manage.py runserver
```

Abrir en el navegador:

http://127.0.0.1:8000/

## Panel de administración

Para acceder al panel administrativo, primero crear un superusuario:

```bash
python manage.py createsuperuser
```

Ingresar a:

http://127.0.0.1:8000/admin/

## Consultas avanzadas con Django ORM

El proyecto implementa diferentes operaciones del ORM:

| Operación | Aplicación |
|---|---|
| filter() | Filtrar eventos y usuarios |
| exclude() | Excluir registros |
| annotate() | Calcular inscripciones |
| aggregate() | Obtener promedios y estadísticas |
| Q() | Realizar búsquedas con condiciones OR |
| F() | Comparar campos de un mismo modelo |
| order_by() | Ordenar resultados |

## Estructura del proyecto

```text
SistemaEventos/
│
├── eventos/
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py
│   ├── migrations/
│   ├── templates/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── sistemaeventos/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Autor

Proyecto académico desarrollado como parte del laboratorio de Desarrollo de Aplicaciones Empresariales, utilizando Django ORM.

**Proyecto:** Sistema de Gestión de Eventos.

**Año:** 2026.