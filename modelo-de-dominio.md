# Modelo de dominio de Nocturna-Shop

Nocturna-Shop es una tienda con catálogo público y varios vendedores. Los compradores agregan productos al carrito y generan pedidos. Los vendedores gestionan productos y consultan ventas. Los administradores gestionan usuarios y catálogo. El clon usa Flask, Jinja, SQLite y Stripe Checkout. Las rutas que se ejecutan están declaradas en `app.py`. El repositorio también contiene un directorio `routes/`, pero el arranque de Flask no registra esos módulos. [Aplicación](app.py#L1) · [Esquema SQLite](database.py#L13)

## Entidades y relaciones

| Concepto | Representación actual | Relaciones y comportamiento |
| --- | --- | --- |
| Usuario | `users` con nombre, correo único, hash bcrypt y un rol | Los roles son comprador (`buyer`), vendedor (`seller`) y administrador (`admin`). El visitante consulta el catálogo sin cuenta. |
| Producto | `products` con nombre, precio, descripción, titular e imagen. La aplicación también espera stock y categoría. | Un vendedor puede tener varios productos. La titularidad admite nulos y el alta administrativa omite el titular. La imagen es un nombre de archivo en `static/uploads`. |
| Categoría | Las rutas consultan `categories(id, name)` y `products.category_id`. | Agrupa productos para el filtro del catálogo y las recomendaciones del detalle. |
| Línea de carrito | `cart` con usuario, producto y cantidad | El carrito se obtiene agrupando las líneas de un comprador. El código intenta mantener una línea por producto y comprador, aunque el esquema carece de una restricción única sobre el par. |
| Dirección | `addresses` con usuario, destinatario, calle, ciudad, estado, código postal y teléfono | Un usuario puede guardar varias. El pedido guarda la dirección como texto, sin referencia a `addresses`. |
| Pedido | `orders` con comprador, total, dirección en texto, método de pago y fecha. Las rutas también esperan un estado. | El pedido pertenece al comprador y puede agrupar productos de distintos vendedores. |
| Línea de pedido | `order_items` con pedido, producto, cantidad y precio unitario al momento de crear la orden | El historial recupera el nombre del producto desde el catálogo. El reporte del vendedor atribuye la línea según el titular actual del producto. |
| Pago | Método y estado en el pedido, más una sesión externa para la tarjeta | El esquema carece de una tabla de pagos o una referencia persistida a Stripe. La integración crea sesiones de Checkout en MXN. |

## Ciclo de compra

1. El visitante busca por nombre, filtra por categoría y consulta el detalle. Un comprador autenticado puede agregar, ajustar y quitar líneas del carrito. El agregado y el incremento comprueban existencias. [Catálogo y carrito](app.py#L299)
2. El checkout muestra el resumen, las direcciones y las opciones de pago. La interfaz de transferencia envía el método, pero omite la dirección seleccionada. El servidor intenta registrar el pedido como `Pendiente de pago`, guardar las líneas, descontar stock y vaciar el carrito. El flujo de confirmación del depósito queda por definir. [Ruta de checkout](app.py#L836) · [Plantilla](templates/checkout.html#L22)
3. Para tarjeta, Stripe recibe las líneas del carrito. La aplicación crea el pedido desde el carrito vigente al regresar a la pantalla de éxito. Ese paso carece de verificación del pago y de protección frente al procesamiento repetido. La dirección se sustituye por texto fijo y la inserción omite el estado. [Flujo de tarjeta](app.py#L925)
4. El comprador consulta sus pedidos y su detalle. El vendedor consulta las líneas vinculadas a sus productos y calcula ventas e ingresos sobre esas líneas, incluidas las pendientes si existen. [Historial](app.py#L556) · [Ventas del vendedor](app.py#L1028)

## Implicaciones para la migración

- El esquema versionado crea seis tablas. Su SQL ejecutado en memoria deja fuera `categories`, `products.stock`, `products.category_id` y `orders.status`. Posteriormente se localizaron una SQLite en Descargas y dos copias históricas en `e09ca32`. Las tres pasaron la revisión de integridad. La copia histórica con 12 pedidos sirve para el primer ensayo. La fuente de datos definitiva queda por confirmar. [Esquema SQLite](database.py#L13) · [Modelo de destino](governance/architecture/domain-model.md)
- Las lecturas de producto usan posiciones de columna inconsistentes. La migración debe mapear campos por nombre y acordar qué hacer con productos sin vendedor, stock o categoría. [Edición](app.py#L215) · [Catálogo](app.py#L454)
- La baja física de un producto puede ocultar líneas en el historial y cambiar los reportes, porque ambos consultan el catálogo vigente. Conviene definir cómo preservar el historial antes de habilitar bajas en el nuevo stack. [Baja de producto](app.py#L283) · [Detalle de pedido](app.py#L572)
- El nuevo stack necesita validar roles y titularidad en cada operación. Las comprobaciones actuales se aplican de forma desigual en el alta de usuarios, las modificaciones de productos y las operaciones del carrito. [Registro](app.py#L52) · [Productos](app.py#L215) · [Carrito](app.py#L357)
