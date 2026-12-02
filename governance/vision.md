# Solution Vision: Nocturna-Shop

## Identity

### Description

Nocturna-Shop reúne productos de varios vendedores en un catálogo público. Los compradores pueden realizar pedidos y consultar su historial. Los vendedores administran sus productos y consultan sus ventas. Los administradores gestionan usuarios y catálogo.

La primera entrega migra la tienda existente a un frontend web y una API con arquitectura hexagonal. La prioridad es conservar los flujos actuales y corregir las brechas de stock, permisos y pagos que comprometen su funcionamiento.

## Outcomes

| **Outcome** | **Description** |
| --- | --- |
| **Continuidad de la tienda** | Visitantes, compradores, vendedores y administradores completan sus flujos de referencia. |
| **Integridad de la compra** | El pedido conserva sus líneas, precios y dirección. El inventario se mantiene consistente y los pagos con tarjeta se verifican antes de confirmar el pedido. |
| **Migración verificable** | La tienda se instala con un esquema versionado y, si existe una base heredada, sus datos se trasladan y reconcilian antes del cambio de versión. |
