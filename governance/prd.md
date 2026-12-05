# PRD: Nocturna-Shop

## Problema

El esquema SQLite del clon omite estructuras que consultan el catálogo y los pedidos. Además, la confirmación de tarjeta depende del retorno del navegador y los permisos se aplican de forma desigual. La migración debe preservar los flujos de la tienda y corregir estas brechas.

## Alcance

La primera entrega cubre catálogo, cuentas, gestión de productos, carrito, direcciones, pedidos, pagos, historial y paneles. La conciliación de transferencias y el seguimiento de envíos se planifican después de la paridad funcional.

## Requisitos

### RF-01: Catálogo público

El visitante puede listar, buscar y filtrar productos, ver su detalle y consultar productos relacionados. [KAN-6](../backlog.md#migración)

### RF-02: Cuentas y permisos

Compradores, vendedores y administradores acceden a sus funciones. Se verifica la titularidad de los recursos y el registro público concede solo roles habilitados. [KAN-5](../backlog.md#migración)

### RF-03: Gestión de productos

El vendedor gestiona sus productos, categorías asignadas, imágenes y stock. El administrador gestiona usuarios y catálogo. Los pedidos históricos permanecen consultables cuando se retira un producto. [KAN-6 y KAN-9](../backlog.md#migración)

### RF-04: Carrito y direcciones

El comprador gestiona las cantidades de su carrito dentro del stock disponible y selecciona una dirección propia para el pedido. [KAN-7](../backlog.md#migración)

### RF-05: Pedidos y pagos

El pedido puede contener productos de varios vendedores y conserva las líneas, los precios y la dirección pactados. La transferencia genera un pedido pendiente. Desde el inicio del intento, hay 10 minutos para confirmar el pago y 15 minutos de reserva. La reserva vencida devuelve las unidades a la disponibilidad. El servidor verifica la tarjeta con Stripe y descuenta inventario una sola vez al confirmar. Si el pago llega tras liberar la reserva, intenta obtener todas las unidades. Si falta alguna, cancela el pedido completo y solicita un único reembolso total. [KAN-8](../backlog.md#migración)

### RF-06: Historial y ventas

El comprador consulta sus pedidos. El vendedor consulta sus propias líneas de venta y las métricas distinguirán las líneas pendientes y pagadas según la regla de ingresos acordada. [KAN-9](../backlog.md#migración)

### RF-07: Migración y puesta en marcha

Una base vacía se instala mediante migraciones. La copia histórica localizada permite ensayar la importación y comprobar relaciones, totales e imágenes. La fuente definitiva queda por confirmar. La salida requiere pruebas de los flujos de referencia y un plan de reversión. [KAN-10](../backlog.md#migración)
