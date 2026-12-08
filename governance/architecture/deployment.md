# Despliegue e imágenes de Nocturna Shop

## Decisiones aprobadas

El stack usa React para la interfaz, FastAPI para la API y PostgreSQL para los
datos. Cloudflare R2 almacenará las imágenes del catálogo mediante un adaptador
compatible con S3. PostgreSQL guardará la clave del objeto. Las imágenes públicas
se servirán desde un dominio propio y el backend conservará las credenciales de
escritura. [API S3 de R2](https://developers.cloudflare.com/r2/get-started/s3/)
[Dominio público de R2](https://developers.cloudflare.com/r2/buckets/public-buckets/)

## Proveedor de hosting pendiente

Render es la propuesta para alojar React, FastAPI y PostgreSQL.

- **React.** Publicar `frontend/dist` como sitio estático en Render después de
  instalar las dependencias del lockfile y generar la compilación de Vite.
  [Sitios estáticos de Render](https://render.com/docs/static-sites)
- **FastAPI.** Ejecutar la API con Uvicorn en un servicio web de Render y
  configurar el origen del frontend en la API para las peticiones del navegador.
  [FastAPI en Render](https://render.com/docs/deploy-fastapi)
- **PostgreSQL.** Usar PostgreSQL 17 administrado en la misma región que FastAPI
  y conectar mediante la red privada del proveedor.
  [Conexión de Render Postgres](https://render.com/docs/postgresql-creating-connecting)

El entorno local utiliza el directorio de imágenes previsto en el diseño y
PostgreSQL en Docker Compose. Las pruebas de arranque se ejecutan sin servicios
en la nube. Las migraciones, los flujos funcionales y la preparación del
despliegue se desarrollan en sus historias del backlog.
