from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, List

from fastapi import FastAPI
from pydantic import BaseModel


class Notification(BaseModel):
    id: str
    channel: str
    recipient: str
    subject: str
    payload: Dict[str, str]
    created_at: datetime


class NotificationCreate(BaseModel):
    channel: str
    recipient: str
    subject: str
    payload: Dict[str, str]


notifications: List[Notification] = []
app = FastAPI(title="Notification Service", version="1.0.0")


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok", "service": "notification"}


@app.get("/notifications", response_model=List[Notification])
def list_notifications() -> List[Notification]:
    return notifications


@app.post("/notify", response_model=Notification, status_code=201)
def create_notification(payload: NotificationCreate) -> Notification:
    note = Notification(
        id=str(uuid.uuid4()),
        channel=payload.channel,
        recipient=payload.recipient,
        subject=payload.subject,
        payload=payload.payload,
        created_at=datetime.utcnow(),
    )
    notifications.append(note)
    return note
