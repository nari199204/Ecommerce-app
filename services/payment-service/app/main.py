from __future__ import annotations

import random
import uuid
from datetime import datetime
from typing import Dict, List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class PaymentRequest(BaseModel):
    user_id: str
    amount: float
    currency: str = "USD"
    card_last4: str


class PaymentReceipt(BaseModel):
    id: str
    user_id: str
    amount: float
    currency: str
    provider: str
    status: str
    created_at: datetime


payments: Dict[str, PaymentReceipt] = {}
app = FastAPI(title="Payment Service", version="1.0.0")


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok", "service": "payment"}


@app.get("/payments", response_model=List[PaymentReceipt])
def list_payments() -> List[PaymentReceipt]:
    return list(payments.values())


@app.post("/payments", response_model=PaymentReceipt, status_code=201)
def create_payment(payload: PaymentRequest) -> PaymentReceipt:
    if payload.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")
    payment_id = str(uuid.uuid4())
    approved = payload.amount <= 1500 and random.random() > 0.1
    status = "approved" if approved else "declined"
    receipt = PaymentReceipt(
        id=payment_id,
        user_id=payload.user_id,
        amount=payload.amount,
        currency=payload.currency,
        provider="NeoPay",
        status=status,
        created_at=datetime.utcnow(),
    )
    payments[payment_id] = receipt
    if status != "approved":
        raise HTTPException(status_code=402, detail=f"Payment declined: {payment_id}")
    return receipt
