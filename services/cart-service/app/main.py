from __future__ import annotations

from typing import Dict, List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class CartItem(BaseModel):
    sku: str
    name: str
    price: float
    quantity: int


class Cart(BaseModel):
    user_id: str
    items: List[CartItem]
    currency: str = "USD"

    @property
    def subtotal(self) -> float:
        return sum(item.price * item.quantity for item in self.items)

    def to_dict(self) -> Dict:
        data = self.dict()
        data["subtotal"] = round(self.subtotal, 2)
        return data


class CartItemPayload(BaseModel):
    sku: str
    name: str
    price: float
    quantity: int


carts: Dict[str, Cart] = {}
app = FastAPI(title="Cart Service", version="1.0.0")


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok", "service": "cart"}


@app.get("/cart/{user_id}")
def get_cart(user_id: str) -> Dict:
    cart = carts.setdefault(user_id, Cart(user_id=user_id, items=[]))
    return cart.to_dict()


@app.post("/cart/{user_id}/items")
def add_item(user_id: str, payload: CartItemPayload) -> Dict:
    if payload.quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be positive")
    cart = carts.setdefault(user_id, Cart(user_id=user_id, items=[]))
    for item in cart.items:
        if item.sku == payload.sku:
            item.quantity += payload.quantity
            break
    else:
        cart.items.append(CartItem(**payload.dict()))
    carts[user_id] = cart
    return cart.to_dict()


@app.delete("/cart/{user_id}/items/{sku}")
def remove_item(user_id: str, sku: str) -> Dict:
    cart = carts.setdefault(user_id, Cart(user_id=user_id, items=[]))
    cart.items = [item for item in cart.items if item.sku != sku]
    carts[user_id] = cart
    return cart.to_dict()


@app.post("/cart/{user_id}/clear")
def clear_cart(user_id: str) -> Dict:
    carts[user_id] = Cart(user_id=user_id, items=[])
    return carts[user_id].to_dict()
