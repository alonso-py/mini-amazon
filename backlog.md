# Backlog de migración de Nocturna-Shop

La primera entrega busca conservar el catálogo y los flujos de comprador, vendedor y administrador. Las correcciones de esquema, permisos, stock e integridad de pagos forman parte de la migración porque condicionan esos flujos. El [modelo de dominio](modelo-de-dominio.md) describe su comportamiento actual.

## Migración

La iniciativa es KAN-4. El arranque local y la conexión a PostgreSQL ya están verificados en la rama de conectividad. Usamos las claves de Jira para el trabajo vigente y el nombre descriptivo para las tareas sin ticket.

| Jira | Alcance | Criterio de aceptación |
| --- | --- | --- |
| KAN-5 | Cuentas y permisos | Comprador, vendedor y administrador acceden a sus flujos. El registro concede roles habilitados y cada recurso privado verifica titularidad. Las cuentas importadas usan hashes compatibles o un proceso acordado de recuperación. |
| KAN-6 | Catálogo e inventario | El visitante lista, busca, filtra y consulta el detalle y relacionados. El vendedor gestiona publicaciones propias con imagen, categoría y stock. Retirar una publicación conserva el historial. |
| KAN-7 | Preparación de compra | El carrito mantiene una línea por publicación, cantidades válidas y un total recalculado. El comprador selecciona una dirección de su titularidad. |
| KAN-8 | Pedidos y pagos | Un carrito válido genera un pedido multivendedor. La reserva dura 15 minutos y el intento abierto se cierra al minuto 10. El servidor verifica el cobro, concilia pedido, importe y moneda y confirma una sola vez. Si Stripe confirma tras liberar la reserva, se obtienen todas las unidades o se cancela y se solicita un reembolso total único. |
| KAN-9 | Posventa y administración | El comprador ve sus pedidos, el vendedor solo sus líneas y el administrador gestiona usuarios y publicaciones según sus permisos. Se conservan los valores históricos. |
| KAN-10 | Datos y puesta en producción | Base vacía instalable con Alembic, ensayo repetible de importación o arranque limpio, paridad de los cuatro perfiles, respaldo y reversión. Si se importan datos, se reconcilian IDs, relaciones, importes e imágenes. |

Las revisiones de Alembic se incorporan con los flujos que necesitan el esquema. Las migraciones fijarán la nulabilidad, relaciones, estados, moneda y precisión. Los datos heredados incompletos se tratan con reglas acordadas antes de importar.

## Orden de entrega

1. Acceso del comprador, detalle del producto y carrito de punta a punta.
2. Pedido por transferencia con dirección propia y reserva.
3. Cuentas, catálogo público y gestión de publicaciones del vendedor.
4. Tarjeta, confirmación tardía y reembolso en modo de prueba.
5. Historial, ventas y administración.
6. Ensayo de datos y preparación de salida.

## Mejoras posteriores

| Historia | Resultado esperado |
| --- | --- |
| Conciliar transferencias | El equipo registra el comprobante y verifica el depósito. El comprador puede consultar el resultado y queda constancia de quién confirmó el pago. |
| Gestionar el envío y seguimiento del pedido | El vendedor puede actualizar el envío de sus artículos y el comprador puede consultar su avance. |

## Stack acordado

| Capa | Tecnologías |
| --- | --- |
| Frontend | React, TypeScript y Vite |
| Componentes | shadcn/ui y Radix UI |
| Acceso a la API | Axios para peticiones HTTP y TanStack Query para el estado de las consultas |
| Backend | Python, FastAPI y Pydantic |
| Persistencia | PostgreSQL, SQLAlchemy y Alembic |
| Pagos | Stripe Checkout para tarjeta y flujo de transferencia bancaria |
| Entorno local | Docker Compose para levantar PostgreSQL |
| Imágenes en desarrollo | Directorio local mediante un adaptador de almacenamiento |
| Imágenes en producción | Cloudflare R2 mediante un adaptador compatible con S3 |

## Arquitectura hexagonal del backend

El backend se organiza como una sola aplicación Python. El dominio contiene las reglas de stock, pedidos y pagos. Los casos de uso coordinan operaciones como agregar un producto al carrito y confirmar un pedido. El dominio y los casos de uso son independientes de FastAPI, SQLAlchemy y Stripe.

FastAPI es el adaptador de entrada para las peticiones de React y las notificaciones de Stripe. Los casos de uso definen los puertos de salida que necesitan para persistir datos, comunicarse con Stripe y almacenar imágenes. Los adaptadores concretos implementan esos puertos y se conectan al iniciar la aplicación.

El pedido por transferencia se prueba con persistencia en memoria y con PostgreSQL. Las pruebas verifican la creación atómica de pedido, líneas, reserva y carrito, y la confirmación con un solo descuento de stock. Las pruebas de tarjeta también cubren recuperación completa de unidades, cancelación y reembolso tras una confirmación tardía. [Diseño del sistema](governance/architecture/system-design.md)

## Decisiones de arranque pendientes

1. Completar el primer flujo en local. El README reúne los [comandos de arranque y pruebas](README.md#arranque-local-del-nuevo-stack). El [proveedor de hosting](governance/architecture/deployment.md#proveedor-de-hosting-pendiente) se decidirá al preparar una demo o la salida.
2. Confirmar qué datos e imágenes se conservarán. La base histórica de referencia en `e09ca32` pasó integridad y contiene 12 pedidos.
3. Acordar quién valida el depósito de transferencia y cómo se contabilizan las ventas pendientes y pagadas.

## Flujos de referencia

| Actor | Caso de referencia | Resultado esperado |
| --- | --- | --- |
| Visitante | Busca un producto por nombre, filtra por categoría y abre el detalle. | El catálogo muestra los resultados correspondientes, su imagen y los productos relacionados. |
| Comprador | Agrega productos de distintos vendedores, elige una dirección propia y compra por transferencia o tarjeta. | Se registra un pedido multivendedor con reserva temporal. El stock se descuenta al confirmar el pago. El comprador encuentra las líneas y los precios acordados en el historial. |
| Vendedor | Publica y edita un producto propio, y consulta sus ventas. | Se actualizan el catálogo y el stock. El reporte muestra las líneas que le corresponden. |
| Administrador | Consulta usuarios, modifica un rol y gestiona productos del catálogo. | Las operaciones se aplican según sus permisos y preservan el historial de pedidos. |
