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

Una transacción crea el pedido multivendedor, reserva todas sus unidades y actualiza el carrito. Cuentas verifica la dirección guardada y Compras conserva una copia con sus líneas históricas. La reserva se libera al minuto 15 si sigue sin consumir. El backend cierra el intento abierto al minuto 10 y, para tarjeta, pide expirar la sesión de Stripe Checkout si continúa abierta.

Cuando llega un pago verificado, una transacción confirma el pedido y descuenta stock una sola vez. Si la reserva venció, la transacción intenta obtener las unidades de todas sus líneas. Si no alcanza, registra la cancelación y una solicitud de reembolso total. La llamada a Stripe se hace fuera de la transacción y se repite de forma idempotente. Las pruebas cubren los casos de uso en memoria y la expiración, el stock concurrente, la confirmación repetida y el reembolso con PostgreSQL. [Backlog de migración](../../backlog.md)

## Decisiones pendientes

El README reúne los [comandos de arranque y pruebas](../../README.md#arranque-local-del-nuevo-stack). El trabajo inicial usa Docker Compose para PostgreSQL y Stripe CLI en modo de prueba. GitHub Actions con PostgreSQL temporal puede cubrir integración.

Render y Railway quedan como alternativas para una demo remota. Se elegirá el [proveedor de producción](deployment.md#proveedor-de-hosting-pendiente) al preparar la salida. También queda por definir quién valida las transferencias.
