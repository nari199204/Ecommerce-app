from __future__ import annotations

from typing import Dict

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class InventoryRecord(BaseModel):
    sku: str
    on_hand: int
    reserved: int = 0

    @property
    def available(self) -> int:
        return self.on_hand - self.reserved


class InventoryAction(BaseModel):
    sku: str
    quantity: int
    reason: str


inventory: Dict[str, InventoryRecord] = {
    "ESP-001": InventoryRecord(sku="ESP-001", on_hand=12, reserved=1),
    "BREW-201": InventoryRecord(sku="BREW-201", on_hand=28, reserved=0),
    "MUG-404": InventoryRecord(sku="MUG-404", on_hand=64, reserved=2),
}

app = FastAPI(title="Inventory Service", version="1.0.0")


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok", "service": "inventory"}


@app.get("/inventory/{sku}", response_model=InventoryRecord)
def get_inventory(sku: str) -> InventoryRecord:
    record = inventory.get(sku)
    if not record:
        raise HTTPException(status_code=404, detail="SKU not found")
    return record


@app.post("/inventory/reserve", response_model=InventoryRecord)
def reserve_stock(action: InventoryAction) -> InventoryRecord:
    record = inventory.get(action.sku)
    if not record:
        raise HTTPException(status_code=404, detail="SKU not found")
    if action.quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be positive")
    if record.available < action.quantity:
        raise HTTPException(status_code=409, detail="Insufficient stock")
    record.reserved += action.quantity
    inventory[action.sku] = record
    return record


@app.post("/inventory/release", response_model=InventoryRecord)
def release_stock(action: InventoryAction) -> InventoryRecord:
    record = inventory.get(action.sku)
    if not record:
        raise HTTPException(status_code=404, detail="SKU not found")
    record.reserved = max(0, record.reserved - action.quantity)
    inventory[action.sku] = record
    return record
