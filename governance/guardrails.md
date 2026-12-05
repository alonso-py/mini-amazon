---
type: guardrails
version: "1.0.0"
---

# Guardrails: Nocturna-Shop

## Guardrails Activos

### Code Quality

| ID | Level | Guardrail | Verification | Derived from |
| --- | --- | --- | --- | --- |
| GR-01 | must-have | El dominio y los casos de uso mantienen sus dependencias hacia el interior. FastAPI, SQLAlchemy y Stripe se conectan mediante adaptadores. | Revisar dependencias y probar casos de uso con dobles en memoria. | [KAN-4](../backlog.md#arquitectura-hexagonal-del-backend) |
| GR-02 | must-have | El servidor valida rol y titularidad al operar sobre recursos privados. | Probar accesos permitidos y rechazados entre cuentas. | [RF-02](prd.md#rf-02-cuentas-y-permisos) |
| GR-03 | must-have | El intento tiene una ventana de 10 minutos y la reserva dura 15 minutos. La reserva vencida se libera. La confirmación del pago y el descuento se registran en una transacción y se aplican una sola vez. | Probar vencimiento, confirmación concurrente, duplicados y dos compras por la última unidad en PostgreSQL. | [RF-05](prd.md#rf-05-pedidos-y-pagos) |
| GR-04 | must-have | El servidor verifica el pago con tarjeta y concilia pedido, importe y moneda. Tras vencer la reserva, recupera todas las unidades o cancela el pedido y solicita un único reembolso total. | Probar confirmación tardía con y sin stock, cancelación y notificaciones duplicadas de Stripe. | [RF-05](prd.md#rf-05-pedidos-y-pagos) |
| GR-05 | must-have | Los cambios de esquema se versionan con Alembic. | Instalar desde cero y ensayar la importación si existe una base heredada. | [RF-07](prd.md#rf-07-migración-y-puesta-en-marcha) |
| GR-06 | must-have | Retirar un producto preserva el detalle histórico de los pedidos afectados. | Consultar un pedido tras retirar uno de sus productos. | [RF-03](prd.md#rf-03-gestión-de-productos) |
