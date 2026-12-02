# Despliegue e imágenes de Nocturna Shop

**Estado propuesto.** Falta confirmar el proveedor para cerrar NOC-01.

- **React.** Publicar `frontend/dist` como sitio estático en Render después de
  instalar las dependencias del lockfile y generar la compilación de Vite.
  [Sitios estáticos de Render](https://render.com/docs/static-sites)
- **FastAPI.** Ejecutar la API con Uvicorn en un servicio web de Render y
  configurar el origen del frontend en la API para las peticiones del navegador.
  [FastAPI en Render](https://render.com/docs/deploy-fastapi)
- **PostgreSQL.** Usar PostgreSQL 17 administrado en la misma región que FastAPI
  y conectar mediante la red privada del proveedor.
  [Conexión de Render Postgres](https://render.com/docs/postgresql-creating-connecting)
- **Imágenes del catálogo.** Usar un bucket de Cloudflare R2 mediante un
  adaptador compatible con S3. Guardar la clave del objeto en PostgreSQL,
  servir las imágenes públicas desde un dominio propio y reservar las
  credenciales de escritura para el backend.
  [API S3 de R2](https://developers.cloudflare.com/r2/get-started/s3/)
  [Dominio público de R2](https://developers.cloudflare.com/r2/buckets/public-buckets/)

El entorno local utiliza el directorio de imágenes previsto en el diseño y
PostgreSQL en Docker Compose. Las pruebas de arranque se ejecutan sin servicios
en la nube. Las migraciones, los flujos funcionales y la preparación del
despliegue se desarrollan en sus historias del backlog.
