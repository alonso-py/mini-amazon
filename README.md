# Mini Amazon

Mini proyecto de e-commerce desarrollado utilizando Python y Flask.

## Características

* Sistema de productos
* Organización modular mediante Blueprints
* Manejo de base de datos SQLite
* Interfaz web tipo tienda online
* Sistema de administración básico

## Tecnologías utilizadas

* Python
* Flask
* HTML
* CSS
* SQLite

## Vista previa

![Inicio](imagenes/inicio.png)

![Inicio de sesión](imagenes/inicio_de_sesion.png)

![Inicio con rol comprador](imagenes/inicio_comprador.png)

![Descripción de productos](imagenes/descripcion_productos.png)

![Carrito](imagenes/carrito.png)

![Panel vendedor](imagenes/panel_vendedor.png)

![Productos vendedor](imagenes/productos_vendedor.png)

![Dashboard vendedor](imagenes/dashboard_vendedor.png)

![Panel admin](imagenes/panel_admin.png)

![Usuarios controlados por admin](imagenes/admi_usuarios.png)

![Productos controlados por admin](imagenes/admin_productos.png)

## Objetivo

Practicar desarrollo backend, organización de proyectos web y manejo de bases de datos utilizando Flask.

## Arranque local del nuevo stack

Necesitas Docker Compose, uv con Python 3.13 y Node.js 20.19+ o 22.12+.
Ejecuta los comandos desde la raíz del repositorio. Si aún no tienes un archivo
`.env`, copia `.env.example` y asigna una contraseña local a
`POSTGRES_PASSWORD`. Si el volumen ya tiene datos, usa la contraseña con la que
se inicializó.

Levanta PostgreSQL y espera que Docker lo reporte como saludable.

```powershell
docker compose --env-file .env up -d --wait db
```

Inicia FastAPI en una terminal.

```powershell
uv run --locked --python 3.13 python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Instala las dependencias e inicia React en otra terminal.

```powershell
npm.cmd --prefix frontend ci
npm.cmd --prefix frontend run dev
```

Abre <http://127.0.0.1:5173/> y comprueba que aparece **API disponible**.
Vite reenvía `/api/health` a FastAPI. La documentación de la API está en
<http://127.0.0.1:8000/docs>.

### Pruebas y compilación

Con PostgreSQL activo, ejecuta las pruebas de FastAPI y SQLAlchemy. Si guardaste
la contraseña en el `.env` de otro checkout, usa esa ruta en ambos comandos que
reciben `--env-file`.

```powershell
uv run --locked --python 3.13 --env-file .env pytest --tb=short
npm.cmd --prefix frontend run build
```

La prueba de PostgreSQL ejecuta `SELECT 1` en `127.0.0.1:5433` como
`nocturna`, en la base `nocturna_shop`. Puedes ajustar la conexión con
`POSTGRES_HOST`, `POSTGRES_PORT`, `POSTGRES_USER` y `POSTGRES_DB`. La prueba HTTP
comprueba que `GET /api/health` devuelve `{"status":"ok"}`.

## Estado del proyecto

En desarrollo.

## Autor

Alonso Flores
