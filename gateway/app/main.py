from __future__ import annotations

import os
from typing import Any, Dict

import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

SERVICE_URLS = {
    "user": os.getenv("USER_SERVICE_URL", "http://user-service:6010"),
    "catalog": os.getenv("CATALOG_SERVICE_URL", "http://catalog-service:6011"),
    "inventory": os.getenv("INVENTORY_SERVICE_URL", "http://inventory-service:6012"),
    "cart": os.getenv("CART_SERVICE_URL", "http://cart-service:6013"),
    "order": os.getenv("ORDER_SERVICE_URL", "http://order-service:6014"),
    "payment": os.getenv("PAYMENT_SERVICE_URL", "http://payment-service:6015"),
    "notification": os.getenv("NOTIFICATION_SERVICE_URL", "http://notification-service:6016"),
    "media": os.getenv("MEDIA_SERVICE_URL", "http://media-service:6017"),
}


class AddToCartRequest(BaseModel):
    sku: str
    quantity: int


class CheckoutRequest(BaseModel):
    user_id: str
    card_last4: str


app = FastAPI(title="Neo Microshop Gateway", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(","),
    allow_methods=["*"],
    allow_headers=["*"],
)
client: httpx.AsyncClient | None = None


@app.on_event("startup")
async def startup() -> None:
    global client
    client = httpx.AsyncClient(timeout=5.0)


@app.on_event("shutdown")
async def shutdown() -> None:
    if client:
        await client.aclose()


def service_url(key: str, path: str) -> str:
    base = SERVICE_URLS[key].rstrip("/")
    path = path if path.startswith("/") else f"/{path}"
    return f"{base}{path}"


async def forward(method: str, key: str, path: str, **kwargs) -> Any:
    if not client:
        raise RuntimeError("HTTP client not initialized")
    resp = await client.request(method, service_url(key, path), **kwargs)
    if resp.status_code >= 400:
        detail = resp.json().get("detail") if resp.headers.get("content-type", "").startswith("application/json") else resp.text
        raise HTTPException(status_code=resp.status_code, detail=detail)
    return resp.json()


@app.get("/health")
async def health() -> Dict[str, Any]:
    return {"status": "ok", "services": list(SERVICE_URLS.keys())}


@app.get("/products")
async def list_products() -> Dict[str, Any]:
    products = await forward("GET", "catalog", "/products")
    return {"items": products}


@app.get("/media/images")
async def list_media_images(category: str | None = None, limit: int = 50) -> Dict[str, Any]:
    params: Dict[str, Any] = {"limit": limit}
    if category:
        params["category"] = category
    images = await forward("GET", "media", "/images", params=params)
    return {"items": images}


@app.get("/media/images/{slug}")
async def get_media_image(slug: str) -> Dict[str, Any]:
    return await forward("GET", "media", f"/images/{slug}")

@app.get("/cart/{user_id}")
async def get_cart(user_id: str) -> Dict[str, Any]:
    return await forward("GET", "cart", f"/cart/{user_id}")


@app.post("/cart/{user_id}/items")
async def add_item(user_id: str, payload: AddToCartRequest) -> Dict[str, Any]:
    product = await forward("GET", "catalog", f"/products/{payload.sku}")
    await forward(
        "POST",
        "inventory",
        "/inventory/reserve",
        json={"sku": payload.sku, "quantity": payload.quantity, "reason": f"cart-{user_id}"},
    )
    body = {
        "sku": product["sku"],
        "name": product["name"],
        "price": product["price"],
        "quantity": payload.quantity,
    }
    return await forward("POST", "cart", f"/cart/{user_id}/items", json=body)


@app.post("/checkout")
async def checkout(payload: CheckoutRequest) -> Dict[str, Any]:
    user = await forward("GET", "user", f"/users/{payload.user_id}")
    cart = await forward("GET", "cart", f"/cart/{payload.user_id}")
    items = cart.get("items", [])
    if not items:
        raise HTTPException(status_code=400, detail="Cart is empty")
    total = cart.get("subtotal", 0)
    payment = await forward(
        "POST",
        "payment",
        "/payments",
        json={
            "user_id": payload.user_id,
            "amount": total,
            "currency": cart.get("currency", "USD"),
            "card_last4": payload.card_last4,
        },
    )
    order = await forward(
        "POST",
        "order",
        "/orders",
        json={
            "user_id": payload.user_id,
            "items": items,
            "total": total,
            "payment_id": payment["id"],
        },
    )
    await forward(
        "POST",
        "notification",
        "/notify",
        json={
            "channel": "email",
            "recipient": user["email"],
            "subject": "Order confirmation",
            "payload": {"orderId": order["id"], "total": str(total)},
        },
    )
    await forward("POST", "cart", f"/cart/{payload.user_id}/clear")
    return {"order": order, "payment": payment}
