# Architecture Overview

Neo Microshop demonstrates a microservices-based ecommerce stack designed for clarity and local experimentation.

## Component Responsibilities

1. **User Service (6010)** — exposes CRUD for lightweight customer profiles and session bootstrap tokens.
2. **Catalog Service (6011)** — stores detailed product metadata, price points, categories, and media references.
3. **Inventory Service (6012)** — maintains per-SKU stock levels and accepts reservation or release commands.
4. **Cart Service (6013)** — builds shopping carts, recalculates totals, and persists selection state per user.
5. **Order Service (6014)** — coordinates order creation, linking user, cart snapshot, inventory reservations, and payments.
6. **Payment Service (6015)** — simulates an external payment processor and issues receipts or declines.
7. **Notification Service (6016)** — records events and simulates email/SMS dispatch for order lifecycle messages.
8. **Media Service (6017)** — persists lookbook image metadata (title, category, remote URL) inside SQLite and exposes a curated gallery API.
9. **Gateway (7000)** — the single public API; orchestrates multi-service flows and presents a simplified contract to the UI.
10. **Web Frontend (3000)** — React single-page app that interacts solely with the gateway.

## Request Flow Example

1. A shopper browses `/products` via the UI → gateway → catalog service to fetch metadata.
2. Adding an item triggers gateway calls to cart and inventory services to reserve quantity.
3. Checkout sequence orchestrated by the gateway:
   - Validate user via user service
   - Fetch cart snapshot
   - Reserve inventory & confirm stock
   - Initiate payment service charge
   - Create order record
   - Emit notification event

## Data Contracts

All services share typed schemas via JSON payloads. Key contracts:

- `Product`: `{ sku, name, description, price, imageUrl }`
- `Cart`: `{ userId, items: [{ sku, name, price, quantity }], subtotal, currency }`
- `Order`: `{ id, userId, items, total, status, paymentId }`
- `PaymentReceipt`: `{ id, amount, status, provider, createdAt }`
- `ImageAsset`: `{ id, slug, title, category, imageUrl, description, photographer, location }`

## Technology Choices

- **Python + FastAPI**: concise async services, built-in docs, uvicorn for dev & prod.
- **httpx**: gateway fan-out with timeout control.
- **React + Vite**: minimal, fast-refresh SPA.
- **Docker Compose**: single command to build/run all services.

## Deployment Notes

- Ports are unique per component; `.env` defaults provided.
- Each service ships with health checks and seeded data for deterministic demos.
- Observability hooks (structured logging + request IDs) ease debugging even without external tooling.
