# Recetario Personal

Una aplicación de escritorio nativa, moderna y minimalista para gestionar tu recetario de cocina personal. Creada con Python y PySide6 (Qt for Python).

## Funcionalidades

- **Gestión Completa de Recetas**: Crea, edita, elimina y duplica tus recetas favoritas.
- **Búsqueda y Filtrado**: Busca recetas al instante y fíltralas por categorías.
- **Categorías**: Organiza tus recetas en categorías personalizables (Pasta, Carne, Pescado, etc.).
- **Calendario de Comidas**: Planifica tus comidas (comida o cena) a través de un calendario integrado.
- **Sistema Anti-Repetición (Sugerencias)**: Recibe sugerencias basadas en el historial de preparación de tus recetas.
- **Completamente Offline**: Toda tu información se guarda en una base de datos local SQLite (`recetario.db`).

## Requisitos

- Python 3.12+
- PySide6
- SQLAlchemy
- PyInstaller (para generar ejecutables)

## Instalación

1. Clona el repositorio.
2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

Para ejecutar la aplicación:

```bash
python main.py
```

## Empaquetado

Puedes generar un ejecutable independiente para tu sistema operativo usando el script `build.py`:

```bash
python build.py
```

El ejecutable se generará en la carpeta `dist/Recetario/`.

## Arquitectura

La aplicación está construida usando un patrón Modelo-Vista-Controlador (MVC):
- **Modelos (`app/models/`)**: Esquemas SQLAlchemy.
- **Vistas (`app/views/` y `app/widgets/`)**: Componentes de interfaz gráfica construidos con PySide6.
- **Controladores (`app/controllers/`)**: Lógica que conecta la UI con los servicios.
- **Servicios (`app/services/`)**: Lógica de negocio y acceso a datos mediante las sesiones de base de datos.
- **Base de Datos (`app/database/`)**: Configuración de conexión y sesión de SQLite.