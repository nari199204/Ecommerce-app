from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class OrderItem(BaseModel):
    sku: str
    name: str
    price: float
    quantity: int


class Order(BaseModel):
    id: str
    user_id: str
    items: List[OrderItem]
    total: float
    currency: str = "USD"
    payment_id: str
    status: str
    created_at: datetime


class OrderCreate(BaseModel):
    user_id: str
    items: List[OrderItem]
    total: float
    payment_id: str


orders: Dict[str, Order] = {}
app = FastAPI(title="Order Service", version="1.0.0")


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok", "service": "order"}


@app.get("/orders", response_model=List[Order])
def list_orders() -> List[Order]:
    return list(orders.values())


@app.get("/orders/{order_id}", response_model=Order)
def get_order(order_id: str) -> Order:
    order = orders.get(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@app.post("/orders", response_model=Order, status_code=201)
def create_order(payload: OrderCreate) -> Order:
    if not payload.items:
        raise HTTPException(status_code=400, detail="Order requires items")
    order_id = str(uuid.uuid4())
    order = Order(
        id=order_id,
        user_id=payload.user_id,
        items=payload.items,
        total=payload.total,
        payment_id=payload.payment_id,
        status="created",
        created_at=datetime.utcnow(),
    )
    orders[order_id] = order
    return order
