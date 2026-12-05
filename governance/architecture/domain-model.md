---
type: architecture_domain_model
project: "Nocturna-Shop"
status: active
bounded_contexts:
  - name: cuentas
    description: Usuarios, roles, permisos y direcciones guardadas.
  - name: catálogo
    description: Publicaciones, categorías, imágenes, titularidad, stock físico y reservas.
  - name: compras
    description: Carrito, pedidos multivendedor, líneas históricas, pagos y reembolsos.
shared_kernel:
  modules: []
---

# Domain Model: Nocturna-Shop

## Contextos de dominio

- **Cuentas.** Una cuenta tiene un rol y administra sus direcciones guardadas. Cada contexto aplica los permisos sobre sus recursos.
- **Catálogo.** La publicación tiene un precio, un vendedor, una categoría y una referencia de imagen cuando corresponde. El agregado de existencias descuenta de la disponibilidad las reservas activas y protege la última unidad. La migración debe decidir cómo tratar las publicaciones heredadas sin titular.
- **Compras.** El carrito mantiene una línea por publicación. El pedido es multivendedor y conserva el vendedor, la cantidad, el precio y una copia de la dirección seleccionada. El intento de pago tiene una ventana de 10 minutos. La reserva dura 15 minutos desde el mismo inicio. El reembolso conserva su propio estado.

## Confirmación y disponibilidad

Al iniciar un pedido se reservan todas sus líneas. Al confirmar el pago se consolida la reserva y se descuenta el stock físico una sola vez. Al vencer sin confirmación, las unidades reservadas vuelven a estar disponibles. Si llega un cobro verificado de Stripe tras liberar la reserva, Catálogo intenta obtener todas las unidades en una sola transacción. Si falta alguna, Compras cancela el pedido y solicita un reembolso total sin duplicarlo ante reintentos.

El pedido conserva sus valores aunque la publicación o la dirección guardada cambien. Cada vendedor consulta únicamente las líneas que se le atribuyeron en el momento de la compra.

Los contextos son límites lógicos de una sola aplicación Python. El [modelo de dominio del clon](../../modelo-de-dominio.md) documenta las tablas actuales, el comportamiento observado y las diferencias con el esquema esperado por las rutas.
