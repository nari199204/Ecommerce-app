# Neo Microshop

Neo Microshop is a mini ecommerce application showcasing a microservices-first architecture. It provides a realistic yet lightweight reference implementation with eight independent backend services, an API gateway, and a React-based storefront UI. Everything in this repository is handcrafted to demonstrate clean service boundaries, containerization, and local orchestration.

## Service Topology

| Component | Port | Tech | Responsibilities |
|-----------|------|------|------------------|
| user-service | 6010 | FastAPI | Manage customer profiles and authentication stubs |
| catalog-service | 6011 | FastAPI | Publish product catalog enriched with media |
| inventory-service | 6012 | FastAPI | Track and reserve SKU stock levels |
| cart-service | 6013 | FastAPI | Maintain per-user carts and pricing snapshots |
| order-service | 6014 | FastAPI | Orchestrate order creation and lifecycle |
| payment-service | 6015 | FastAPI | Mock payment provider with stateful receipts |
| notification-service | 6016 | FastAPI | Emit order and fulfillment notifications |
| media-service | 6017 | FastAPI + SQLite | Persist 20+ lookbook images and metadata |
| gateway | 7000 | FastAPI | Aggregate requests, enforce flows across services |
| web-frontend | 3000 | React + Vite | Customer-facing SPA consuming gateway APIs |

Most services are stateless and rely on in-memory stores for brevity. The media-service uses SQLite to persist the curated gallery dataset so that the image library survives container restarts.

## Running Locally

1. Install prerequisites: Docker, Docker Compose, Node.js (18+), and Python 3.11+
2. Populate sample images once (Vite serves them statically):
   ```bash
   ./scripts/fetch_sample_assets.sh
   ```
3. Build and start the full stack:
   ```bash
   docker compose up --build
   ```
4. Browse to `http://localhost:3000` for the storefront or `http://localhost:7000/docs` for the API gateway explorer.

## Development Workflow

- Each service runs independently via `uvicorn app.main:app --reload --port <PORT>`
- The gateway composes calls using `httpx.AsyncClient`
- The React UI resides under `web-frontend` and proxies API calls to the gateway

Refer to `docs/ARCHITECTURE.md` for sequence diagrams, API contracts, and design decisions.
