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

## Prueba de conexión a PostgreSQL

La prueba del nuevo backend abre una conexión con SQLAlchemy y psycopg, ejecuta
`SELECT 1` y comprueba que devuelve el entero `1`.

Desde el directorio que contiene la configuración de Docker Compose de Nocturna
Shop, guarda `POSTGRES_PASSWORD` en el archivo local `.env` y levanta el servicio.
Si el volumen ya está inicializado, usa la contraseña con la que se creó.

```powershell
docker compose up -d --wait db
```

Desde la raíz de este checkout, ejecuta la prueba con uv y Python 3.13.
Si Docker Compose está en otro checkout, sustituye `.env` por la ruta a su archivo.

```powershell
uv run --locked --python 3.13 --env-file .env pytest --tb=short
```

La conexión usa `127.0.0.1:5433`, el usuario `nocturna` y la base
`nocturna_shop`. Puedes ajustar esos valores con `POSTGRES_HOST`, `POSTGRES_PORT`,
`POSTGRES_USER` y `POSTGRES_DB`.

## Estado del proyecto

En desarrollo.

## Autor

Alonso Flores
