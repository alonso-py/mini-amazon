---
type: architecture_domain_model
project: "Nocturna-Shop"
status: active
bounded_contexts:
  - name: cuentas
    description: Usuarios, roles y permisos.
  - name: catálogo
    description: Productos, categorías, imágenes, titularidad y stock.
  - name: compras
    description: Carrito, direcciones, pedidos, líneas de pedido y pagos.
shared_kernel:
  modules: []
---

# Domain Model: Nocturna-Shop

## Contextos de dominio

- **Cuentas.** Un usuario tiene un rol. Los roles son comprador, vendedor y administrador. Los permisos limitan los recursos que cada cuenta puede administrar.
- **Catálogo.** Una categoría agrupa productos. Un producto puede vincularse a un vendedor, tiene precio y stock, y puede tener una imagen. La migración debe decidir cómo tratar los productos heredados sin titular.
- **Compras.** Un comprador puede guardar direcciones y tener varias líneas de carrito. Al comprar se crea un pedido con líneas, precios unitarios y una dirección. Un pedido puede contener productos de varios vendedores. Stripe verifica la tarjeta y la transferencia inicia como pendiente. El historial y los reportes se derivan de las líneas de pedido.

Los contextos son límites lógicos de una sola aplicación Python. El [modelo de dominio del clon](../../modelo-de-dominio.md) documenta las tablas actuales, el comportamiento observado y las diferencias con el esquema esperado por las rutas.
