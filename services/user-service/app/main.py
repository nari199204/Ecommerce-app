from __future__ import annotations

from datetime import datetime
from typing import Dict, List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr


class User(BaseModel):
    id: str
    name: str
    email: EmailStr
    loyalty_tier: str
    created_at: datetime


class UserCreate(BaseModel):
    name: str
    email: EmailStr


class UserUpdate(BaseModel):
    name: str | None = None
    loyalty_tier: str | None = None


def seed_users() -> Dict[str, User]:
    now = datetime.utcnow()
    seeded: Dict[str, User] = {}
    fixtures = [
        ("usr-maya", "Maya Patel", "maya@example.com", "gold"),
        ("usr-jonah", "Jonah Bishop", "jonah@example.com", "silver"),
        ("usr-alyssa", "Alyssa Chen", "alyssa@example.com", "platinum"),
    ]
    for user_id, name, email, tier in fixtures:
        seeded[user_id] = User(
            id=user_id,
            name=name,
            email=email,
            loyalty_tier=tier,
            created_at=now,
        )
    return seeded


app = FastAPI(title="User Service", version="1.0.0")
users: Dict[str, User] = seed_users()


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok", "service": "user"}


@app.get("/users", response_model=List[User])
def list_users() -> List[User]:
    return list(users.values())


@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: str) -> User:
    user = users.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.post("/users", response_model=User, status_code=201)
def create_user(payload: UserCreate) -> User:
    user_id = f"usr-{len(users) + 1:04d}"
    user = User(
        id=user_id,
        name=payload.name,
        email=payload.email,
        loyalty_tier="bronze",
        created_at=datetime.utcnow(),
    )
    users[user_id] = user
    return user


@app.put("/users/{user_id}", response_model=User)
def update_user(user_id: str, payload: UserUpdate) -> User:
    user = users.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    update_data = payload.dict(exclude_unset=True)
    updated = user.copy(update=update_data)
    users[user_id] = updated
    return updated
