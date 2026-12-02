---
type: guardrails
version: "1.0.0"
---

# Guardrails: Nocturna-Shop

## Guardrails Activos

### Code Quality

| ID | Level | Guardrail | Verification | Derived from |
| --- | --- | --- | --- | --- |
| GR-01 | must-have | El dominio y los casos de uso mantienen sus dependencias hacia el interior. FastAPI, SQLAlchemy y Stripe se conectan mediante adaptadores. | Revisar dependencias y probar casos de uso con dobles en memoria. | [NOC-01](../backlog.md#arquitectura-hexagonal-del-backend) |
| GR-02 | must-have | El servidor valida rol y titularidad al operar sobre recursos privados. | Probar accesos permitidos y rechazados entre cuentas. | [RF-02](prd.md#rf-02-cuentas-y-permisos) |
| GR-03 | must-have | La creación del pedido mantiene consistentes sus líneas, el stock y el carrito. Los reintentos preservan el resultado de la compra. | Probar reversión y repetición con PostgreSQL. | [RF-05](prd.md#rf-05-pedidos-y-pagos) |
| GR-04 | must-have | El servidor verifica el pago con tarjeta y concilia pedido, importe y moneda. | Probar éxito, cancelación y notificaciones duplicadas de Stripe. | [RF-05](prd.md#rf-05-pedidos-y-pagos) |
| GR-05 | must-have | Los cambios de esquema se versionan con Alembic. | Instalar desde cero y ensayar la importación si existe una base heredada. | [RF-07](prd.md#rf-07-migración-y-puesta-en-marcha) |
| GR-06 | must-have | Retirar un producto preserva el detalle histórico de los pedidos afectados. | Consultar un pedido tras retirar uno de sus productos. | [RF-03](prd.md#rf-03-gestión-de-productos) |
