# PRD: Nocturna-Shop

## Problema

El esquema SQLite del clon omite estructuras que consultan el catálogo y los pedidos. Además, la confirmación de tarjeta depende del retorno del navegador y los permisos se aplican de forma desigual. La migración debe preservar los flujos de la tienda y corregir estas brechas.

## Alcance

La primera entrega cubre catálogo, cuentas, gestión de productos, carrito, direcciones, pedidos, pagos, historial y paneles. La conciliación de transferencias y el seguimiento de envíos se planifican después de la paridad funcional.

## Requisitos

### RF-01: Catálogo público

El visitante puede listar, buscar y filtrar productos, ver su detalle y consultar productos relacionados. [NOC-05](../backlog.md#migración)

### RF-02: Cuentas y permisos

Compradores, vendedores y administradores acceden a sus funciones. Se verifica la titularidad de los recursos y el registro público concede solo roles habilitados. [NOC-04](../backlog.md#migración)

### RF-03: Gestión de productos

El vendedor gestiona sus productos, categorías asignadas, imágenes y stock. El administrador gestiona usuarios y catálogo. Los pedidos históricos permanecen consultables cuando se retira un producto. [NOC-06 y NOC-11](../backlog.md#migración)

### RF-04: Carrito y direcciones

El comprador gestiona las cantidades de su carrito dentro del stock disponible y selecciona una dirección propia para el pedido. [NOC-07](../backlog.md#migración)

### RF-05: Pedidos y pagos

La transferencia genera un pedido pendiente. Stripe confirma la tarjeta por el servidor. El pedido conserva las líneas, el precio unitario y la dirección, y los reintentos mantienen consistentes el pedido, el stock y el carrito. [NOC-08 y NOC-09](../backlog.md#migración)

### RF-06: Historial y ventas

El comprador consulta sus pedidos. El vendedor consulta sus propias líneas de venta y las métricas distinguen los pedidos pendientes según la regla acordada. [NOC-10](../backlog.md#migración)

### RF-07: Migración y puesta en marcha

Una base vacía se instala mediante migraciones. Si existen datos de origen, se ensaya su importación y se comprueban relaciones, totales e imágenes. La salida requiere pruebas de los flujos de referencia y un plan de reversión. [NOC-02, NOC-03 y NOC-12](../backlog.md#migración)
