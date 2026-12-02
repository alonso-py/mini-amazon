# Backlog de migración de Nocturna-Shop

La primera entrega busca conservar el catálogo y los flujos de comprador, vendedor y administrador. Las correcciones de esquema, permisos, stock e integridad de pagos forman parte de la migración porque condicionan esos flujos. El [modelo de dominio](modelo-de-dominio.md) describe su comportamiento actual.

## Migración

Todas las historias están pendientes. La prioridad y el orden son iniciales. `P0` bloquea la salida y `P1` completa la paridad funcional.

| ID | Prioridad | Historia | Criterios de aceptación | Depende de |
| --- | --- | --- | --- | --- |
| NOC-01 | P0 | Definir el stack y la arquitectura de destino y registrar los flujos de referencia | Quedan acordados backend, frontend, base de datos, almacenamiento de imágenes y entorno de despliegue. El diseño documenta los límites entre dominio, casos de uso y adaptadores, con un flujo de referencia que pueda probarse en memoria. Hay casos de referencia para visitante, comprador, vendedor y administrador, con comandos de arranque y pruebas. | — |
| NOC-02 | P0 | Reconciliar y versionar el esquema | Una base vacía se instala por migraciones. El esquema cubre las seis tablas existentes y la categoría, el stock y el estado usados por las rutas. Quedan explícitas las reglas de nulabilidad, relaciones, moneda y precisión monetaria. | NOC-01 |
| NOC-03 | P0 | Inventariar y ensayar el traslado de datos e imágenes | Si existe una base de origen, una copia autorizada permite verificar su esquema, conteos, IDs, relaciones, hashes, totales y archivos referenciados. La importación detecta datos inconsistentes y se puede repetir sin duplicados. Si se arrancará sin datos heredados, esa decisión queda registrada y se ensaya con datos de prueba. | NOC-02 |
| NOC-04 | P0 | Migrar cuentas, sesiones y permisos | Comprador, vendedor y administrador pueden acceder a sus flujos. Las cuentas importadas pueden iniciar sesión con los hashes compatibles o seguir el proceso de recuperación acordado. El registro público concede solo roles habilitados y las pruebas verifican el aislamiento entre cuentas. | NOC-02 |
| NOC-05 | P0 | Migrar el catálogo público | Un visitante puede listar, buscar, filtrar, consultar detalle y ver productos relacionados. Las imágenes cargan y se manejan productos con datos heredados incompletos según la regla acordada. | NOC-02 |
| NOC-06 | P1 | Migrar la gestión de catálogo del vendedor | El vendedor lista, publica, edita y retira sus productos con imagen, categoría y stock. Las bajas preservan el historial y las operaciones respetan la titularidad. | NOC-04, NOC-05 |
| NOC-07 | P0 | Migrar el carrito y las direcciones | El comprador gestiona sus líneas, ve cantidades y total, guarda direcciones y selecciona una propia. El carrito mantiene una línea por producto, respeta el stock y conserva la dirección seleccionada al continuar al pago. | NOC-04, NOC-05 |
| NOC-08 | P0 | Migrar el pedido por transferencia | Un carrito válido genera un solo pedido pendiente, con sus líneas, precio unitario y dirección. El equipo acuerda cuándo descontar o reservar existencias. Los reintentos mantienen pedido, stock y carrito consistentes. | NOC-07 |
| NOC-09 | P0 | Migrar el pago con tarjeta | Stripe confirma el resultado en el servidor y se vincula al pedido con importe y moneda validados. Reintentos y notificaciones repetidas conservan un solo pedido y aplican el stock una sola vez. Se prueban éxito, cancelación y fallo con credenciales de prueba. | NOC-07, NOC-08 |
| NOC-10 | P1 | Migrar el historial del comprador y las ventas del vendedor | Cada comprador ve sus pedidos y detalles. El vendedor ve sus líneas, subtotales y métricas. Los reportes conservan el historial al retirar productos y distinguen pedidos pendientes según la regla de negocio acordada. | NOC-06, NOC-08, NOC-09 |
| NOC-11 | P1 | Migrar el panel de administración | El administrador lista, edita y da de baja usuarios, y lista, crea y retira productos. Las operaciones respetan permisos y las reglas acordadas para conservar pedidos y ventas. | NOC-04, NOC-06 |
| NOC-12 | P0 | Verificar la paridad y preparar el cambio de versión | Se pasan pruebas de los tres roles, catálogo público, compra, permisos y consistencia de pedidos. Se ensaya la instalación y, si hay datos heredados, el traslado y la reconciliación. Quedan definidos el respaldo y la reversión antes del cambio de versión. | NOC-03, NOC-10, NOC-11 |

## Mejoras posteriores

| ID | Historia | Resultado esperado |
| --- | --- | --- |
| NOC-13 | Conciliar transferencias | El equipo registra el comprobante y verifica el depósito. El comprador puede consultar el resultado y queda constancia de quién confirmó el pago. |
| NOC-14 | Gestionar el envío y seguimiento del pedido | El vendedor puede actualizar el envío de sus artículos y el comprador puede consultar su avance. |

## Stack acordado en NOC-01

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

El flujo de referencia será el pedido por transferencia de NOC-08. El caso de uso debe poder probarse con persistencia en memoria. Las pruebas de integración con PostgreSQL comprobarán que el pedido, el stock y el carrito se actualicen en una sola transacción.

## Decisiones de arranque pendientes

1. Confirmar el [proveedor de hosting](governance/architecture/deployment.md#proveedor-de-hosting-pendiente) para cerrar NOC-01. Los [comandos de arranque y pruebas](README.md#arranque-local-del-nuevo-stack) están en el README.
2. Confirmar si hay una base de datos y un directorio de imágenes que deban trasladarse en NOC-03.
3. Acordar cuándo se reserva o descuenta stock y qué significa una venta en los reportes para completar NOC-08 a NOC-10.

## Flujos de referencia de NOC-01

| Actor | Caso de referencia | Resultado esperado |
| --- | --- | --- |
| Visitante | Busca un producto por nombre, filtra por categoría y abre el detalle. | El catálogo muestra los resultados correspondientes, su imagen y los productos relacionados. |
| Comprador | Agrega un producto, elige una dirección propia y compra por transferencia o tarjeta. | La transferencia genera un pedido pendiente. La tarjeta confirma el pedido tras verificación de Stripe. El comprador encuentra sus líneas y precios en el historial. |
| Vendedor | Publica y edita un producto propio, y consulta sus ventas. | Se actualizan el catálogo y el stock. El reporte muestra las líneas que le corresponden. |
| Administrador | Consulta usuarios, modifica un rol y gestiona productos del catálogo. | Las operaciones se aplican según sus permisos y preservan el historial de pedidos. |
