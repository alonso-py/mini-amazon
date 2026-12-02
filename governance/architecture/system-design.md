---
type: architecture_design
project: "Nocturna-Shop"
status: active
layers:
  - name: dominio
    description: Reglas de stock, pedidos y pagos.
  - name: aplicación
    description: Casos de uso y puertos de salida.
  - name: adaptadores
    description: HTTP, persistencia, pagos y almacenamiento de imágenes.
---

# System Design: Nocturna-Shop

## Diseño de destino

React consume la API de FastAPI. El backend es una sola aplicación con arquitectura hexagonal. FastAPI traduce peticiones y notificaciones a llamadas a los casos de uso. Los casos de uso coordinan el dominio y llaman a sus puertos de salida. Los adaptadores se conectan al arrancar la aplicación.

| Componente | Responsabilidad | Tecnología |
| --- | --- | --- |
| Tienda web | Catálogo, compra y paneles por rol. | React, TypeScript, Vite, shadcn/ui y Radix UI |
| Cliente HTTP | Peticiones y estado de consultas. | Axios y TanStack Query |
| Adaptador HTTP | Validación de entrada y conexión con los casos de uso. | FastAPI y Pydantic |
| Persistencia | Consultas, transacciones y esquema versionado. | PostgreSQL, SQLAlchemy y Alembic |
| Pagos | Creación de la sesión de tarjeta y confirmación del resultado. | Stripe Checkout |
| Imágenes | Guarda y recupera las imágenes del catálogo a través de un puerto. | Directorio local en desarrollo y Cloudflare R2 en producción |
| Entorno local | Levanta PostgreSQL para desarrollo y pruebas de integración. | Docker Compose |

## Flujo de referencia

El [pedido por transferencia](../../backlog.md#arquitectura-hexagonal-del-backend) se podrá probar con persistencia en memoria. La integración con PostgreSQL verificará que crear el pedido y aplicar sus cambios de stock y carrito sea una sola transacción.

## Decisiones pendientes

Queda por confirmar el [proveedor de hosting](deployment.md#proveedor-de-hosting-pendiente). Los [comandos de arranque y pruebas](../../README.md#arranque-local-del-nuevo-stack) cubren el entorno local.
