from __future__ import annotations

from typing import Dict, List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class Product(BaseModel):
    sku: str
    name: str
    description: str
    price: float
    currency: str = "USD"
    category: str
    image_url: str
    rating: float


def seed_products(base_url: str) -> Dict[str, Product]:
    return {
        "ESP-001": Product(
            sku="ESP-001",
            name="Barista Pro Espresso Machine",
            description="Cafe-grade espresso maker with PID temperature control.",
            price=899.0,
            category="equipment",
            image_url=f"{base_url}/espresso-maker.jpg",
            rating=4.9,
        ),
        "BREW-201": Product(
            sku="BREW-201",
            name="Copper Pour-Over Kit",
            description="Hand-crafted pour-over stand with artisan carafe.",
            price=219.0,
            category="brewing",
            image_url=f"{base_url}/pour-over-kit.jpg",
            rating=4.7,
        ),
        "MUG-404": Product(
            sku="MUG-404",
            name="Stoneware Tasting Mug",
            description="12oz kiln-fired mug with heat-retaining walls.",
            price=48.0,
            category="drinkware",
            image_url=f"{base_url}/artisan-mug.jpg",
            rating=4.6,
        ),
    }


MEDIA_BASE = "http://localhost:3000/images"
app = FastAPI(title="Catalog Service", version="1.0.0")
products: Dict[str, Product] = seed_products(MEDIA_BASE)


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok", "service": "catalog"}


@app.get("/products", response_model=List[Product])
def list_products() -> List[Product]:
    return list(products.values())


@app.get("/products/{sku}", response_model=Product)
def get_product(sku: str) -> Product:
    product = products.get(sku)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.get("/categories", response_model=List[str])
def list_categories() -> List[str]:
    return sorted({p.category for p in products.values()})
