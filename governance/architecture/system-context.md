---
type: architecture_context
project: "Nocturna-Shop"
status: active
tech_stack:
  frontend: React, TypeScript, Vite, shadcn/ui, Radix UI, Axios y TanStack Query
  backend: Python, FastAPI y Pydantic
  database: PostgreSQL, SQLAlchemy y Alembic
  local_environment: Docker Compose y directorio local de imágenes
external_dependencies:
  - Stripe Checkout
  - Cloudflare R2 en producción
users:
  - visitante
  - comprador
  - vendedor
  - administrador
governed_by:
  - governance/prd.md
  - governance/guardrails.md
---

# System Context: Nocturna-Shop

El visitante consulta el catálogo. El comprador utiliza la tienda para hacer pedidos. El vendedor administra sus productos y consulta ventas. El administrador mantiene usuarios y catálogo. Stripe procesa los pagos con tarjeta.

## Diagrama de contexto

```mermaid
flowchart LR
    V[Visitante] --> N[Nocturna-Shop]
    C[Comprador] --> N
    S[Vendedor] --> N
    A[Administrador] --> N
    N -->|Crea o cierra sesiones y solicita reembolsos| P[Stripe Checkout]
    P -->|Notifica el resultado| N
    N -->|Guarda imágenes| R[Cloudflare R2]
```

## Interfaces externas

| Sistema | Dirección | Protocolo | Descripción |
| --- | --- | --- | --- |
| Stripe Checkout | Salida | HTTPS | El servidor inicia el pago con tarjeta en MXN, cierra sesiones abiertas y solicita devoluciones si corresponde. |
| Stripe | Entrada | HTTPS | El servidor recibe y verifica las notificaciones antes de confirmar el pago. |
| Cloudflare R2 | Salida | HTTPS | El adaptador guarda imágenes de catálogo en producción. La base conserva la clave del objeto. |
