from __future__ import annotations

import os
from typing import List, Optional

from fastapi import Depends, FastAPI, HTTPException
from sqlmodel import Field, Session, SQLModel, create_engine, select

DATABASE_URL = os.getenv("MEDIA_DB_URL", "sqlite:///data/media.db")
if DATABASE_URL.startswith("sqlite:///"):
    db_path = DATABASE_URL.replace("sqlite:///", "", 1)
    directory = os.path.dirname(db_path)
    if directory:
        os.makedirs(directory, exist_ok=True)

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})


class ImageAsset(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    slug: str = Field(index=True, unique=True)
    title: str
    category: str
    image_url: str
    description: str
    photographer: Optional[str] = None
    location: Optional[str] = None


class ImageCreate(SQLModel):
    slug: str
    title: str
    category: str
    image_url: str
    description: str
    photographer: Optional[str] = None
    location: Optional[str] = None


class ImageRead(ImageCreate):
    id: int


app = FastAPI(title="Media Service", version="1.0.0")


def get_session() -> Session:
    with Session(engine) as session:
        yield session


def seed_payload() -> List[ImageCreate]:
    base: List[dict[str, str]] = [
        {
            "slug": "sunrise-roastery",
            "title": "Sunrise Roastery",
            "category": "roastery",
            "image_url": "https://images.unsplash.com/photo-1485808191679-5f86510681a2?auto=format&fit=crop&w=1200&q=80",
            "description": "Roaster charging the drum for a dawn batch.",
            "photographer": "rawpixel",
            "location": "Portland, OR",
        },
        {
            "slug": "latte-art-closeup",
            "title": "Latte Art Close-Up",
            "category": "coffee",
            "image_url": "https://images.unsplash.com/photo-1485808191679-5f86510681a2?auto=format&fit=crop&w=1200&q=80",
            "description": "Tulip pour with immaculate crema contrast.",
            "photographer": "Nathan Dumlao",
            "location": "Los Angeles, CA",
        },
        {
            "slug": "cupping-flight",
            "title": "Cupping Flight",
            "category": "tasting",
            "image_url": "https://images.unsplash.com/photo-1447933601403-0c6688de566e?auto=format&fit=crop&w=1200&q=80",
            "description": "Sample trays scored for sweetness and balance.",
            "photographer": "Tyler Nix",
            "location": "Oakland, CA",
        },
        {
            "slug": "espresso-shot-pull",
            "title": "Espresso Shot Pull",
            "category": "bar",
            "image_url": "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?auto=format&fit=crop&w=1200&q=80",
            "description": "Bottomless portafilter showcasing syrupy extraction.",
            "photographer": "Karl Fredrickson",
            "location": "Seattle, WA",
        },
        {
            "slug": "aeropress-camp",
            "title": "Camp AeroPress",
            "category": "outdoor",
            "image_url": "https://images.unsplash.com/photo-1481391032119-d89fee407e44?auto=format&fit=crop&w=1200&q=80",
            "description": "Trailhead brew kit staged beside alpine lake.",
            "photographer": "Lukas Budimaier",
            "location": "Banff, Canada",
        },
        {
            "slug": "chemex-window",
            "title": "Chemex Window Light",
            "category": "home",
            "image_url": "https://images.unsplash.com/photo-1509223197845-458d87318791?auto=format&fit=crop&w=1200&q=80",
            "description": "Golden hour gently lighting a Chemex pour.",
            "photographer": "Manki Kim",
            "location": "New York, NY",
        },
        {
            "slug": "green-beans-sorting",
            "title": "Green Beans Sorting",
            "category": "origin",
            "image_url": "https://images.unsplash.com/photo-1461023058943-07fcbe16d735?auto=format&fit=crop&w=1200&q=80",
            "description": "Producers preparing microlot parchment beans.",
            "photographer": "Jeff Sheldon",
            "location": "Antioquia, Colombia",
        },
        {
            "slug": "espresso-ritual",
            "title": "Espresso Ritual",
            "category": "bar",
            "image_url": "https://images.unsplash.com/photo-1512568400610-62da28bc8a13?auto=format&fit=crop&w=1200&q=80",
            "description": "Dialing in with precision scale and VST basket.",
            "photographer": "Crew",
            "location": "Austin, TX",
        },
        {
            "slug": "cold-brew-lab",
            "title": "Cold Brew Lab",
            "category": "brew",
            "image_url": "https://images.unsplash.com/photo-1485808191679-5f86510681a2?auto=format&fit=crop&w=1200&q=80",
            "description": "Slow drip towers lined for overnight extraction.",
            "photographer": "Nathan Dumlao",
            "location": "San Diego, CA",
        },
        {
            "slug": "grinder-calibration",
            "title": "Grinder Calibration",
            "category": "gear",
            "image_url": "https://images.unsplash.com/photo-1470337458703-46ad1756a187?auto=format&fit=crop&w=1200&q=80",
            "description": "Titan flat burrs mid-alignment and cleaning.",
            "photographer": "Mike Kenneally",
            "location": "Chicago, IL",
        },
        {
            "slug": "origin-hand-pick",
            "title": "Origin Hand Pick",
            "category": "origin",
            "image_url": "https://images.unsplash.com/photo-1507915135761-41a0a222c709?auto=format&fit=crop&w=1200&q=80",
            "description": "Selective harvest for peak ripeness cherries.",
            "photographer": "Rod Long",
            "location": "Huehuetenango, Guatemala",
        },
        {
            "slug": "coffee-bag-lineup",
            "title": "Roaster Bag Lineup",
            "category": "product",
            "image_url": "https://images.unsplash.com/photo-1485808191679-5f86510681a2?auto=format&fit=crop&w=1200&q=80",
            "description": "Seasonal blends ready for QC cupping.",
            "photographer": "Battlecreek Coffee",
            "location": "Grand Rapids, MI",
        },
        {
            "slug": "espresso-tonic",
            "title": "Espresso Tonic",
            "category": "coffee",
            "image_url": "https://images.unsplash.com/photo-1485808191679-5f86510681a2?auto=format&fit=crop&w=1200&q=80",
            "description": "Citrus zest floating over sparkling tonic shot.",
            "photographer": "Jakub Dziubak",
            "location": "Warsaw, Poland",
        },
        {
            "slug": "farm-sunrise",
            "title": "Farm Sunrise",
            "category": "origin",
            "image_url": "https://images.unsplash.com/photo-1433704045013-4c5840d224b6?auto=format&fit=crop&w=1200&q=80",
            "description": "Mist rolling through high-elevation farm rows.",
            "photographer": "Tina Dawson",
            "location": "Nyeri, Kenya",
        },
        {
            "slug": "espresso-station",
            "title": "Espresso Station",
            "category": "gear",
            "image_url": "https://images.unsplash.com/photo-1509042239860-f550ce710b93?auto=format&fit=crop&w=1200&q=80",
            "description": "Home bar with dual boilers and weigh-to-brew scale.",
            "photographer": "Kari Shea",
            "location": "Boston, MA",
        },
        {
            "slug": "v60-routine",
            "title": "V60 Routine",
            "category": "brew",
            "image_url": "https://images.unsplash.com/photo-1459257868276-5e65389e2722?auto=format&fit=crop&w=1200&q=80",
            "description": "Controlled spiral pour over thick bloom.",
            "photographer": "Karl Fredrickson",
            "location": "Brooklyn, NY",
        },
        {
            "slug": "scales-and-timers",
            "title": "Scales & Timers",
            "category": "gear",
            "image_url": "https://images.unsplash.com/photo-1459257868276-5e65389e2722?auto=format&fit=crop&w=1200&q=80",
            "description": "Workflow tools staged for dialing espresso.",
            "photographer": "Karl Fredrickson",
            "location": "Brooklyn, NY",
        },
        {
            "slug": "americano-break",
            "title": "Americano Break",
            "category": "coffee",
            "image_url": "https://images.unsplash.com/photo-1459257868276-5e65389e2722?auto=format&fit=crop&w=1200&q=80",
            "description": "Cafe stool moment with steaming mug.",
            "photographer": "Karl Fredrickson",
            "location": "Brooklyn, NY",
        },
        {
            "slug": "beans-and-scoops",
            "title": "Beans & Scoops",
            "category": "product",
            "image_url": "https://images.unsplash.com/photo-1459257868276-5e65389e2722?auto=format&fit=crop&w=1200&q=80",
            "description": "Fresh roasted beans staged for retail packaging.",
            "photographer": "Brigitte Tohm",
            "location": "Berlin, Germany",
        },
        {
            "slug": "vintage-espresso",
            "title": "Vintage Espresso Machine",
            "category": "gear",
            "image_url": "https://images.unsplash.com/photo-1447933601403-0c6688de566e?auto=format&fit=crop&w=1200&q=80",
            "description": "Restored lever machine on walnut bar.",
            "photographer": "Tyler Nix",
            "location": "Oakland, CA",
        },
        {
            "slug": "campfire-coffee",
            "title": "Campfire Coffee",
            "category": "outdoor",
            "image_url": "https://images.unsplash.com/photo-1485808191679-5f86510681a2?auto=format&fit=crop&w=1200&q=80",
            "description": "Enamel kettle simmering over embers.",
            "photographer": "Autumn Studio",
            "location": "Flagstaff, AZ",
        },
        {
            "slug": "espresso-flight",
            "title": "Espresso Flight",
            "category": "tasting",
            "image_url": "https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&w=1200&q=80",
            "description": "Comparing roast curves shot-for-shot.",
            "photographer": "Dan Smedley",
            "location": "London, UK",
        },
        {
            "slug": "beans-profiling",
            "title": "Beans Profiling",
            "category": "roastery",
            "image_url": "https://images.unsplash.com/photo-1447933601403-0c6688de566e?auto=format&fit=crop&w=1200&q=80",
            "description": "Color tracking roasted beans for QA.",
            "photographer": "Tyler Nix",
            "location": "Oakland, CA",
        },
        {
            "slug": "espresso-macro",
            "title": "Espresso Macro",
            "category": "coffee",
            "image_url": "https://images.unsplash.com/photo-1494415859740-21e878dd929d?auto=format&fit=crop&w=1200&q=80",
            "description": "Crema layers framed with tele lens.",
            "photographer": "Lily Banse",
            "location": "Vancouver, BC",
        },
        {
            "slug": "brew-class",
            "title": "Brew Class",
            "category": "education",
            "image_url": "https://images.unsplash.com/photo-1500989145603-8e7ef71d639e?auto=format&fit=crop&w=1200&q=80",
            "description": "Students practicing latte art fundamentals.",
            "photographer": "Brooke Lark",
            "location": "Salt Lake City, UT",
        },
    ]
    return [ImageCreate(**item) for item in base]


@app.on_event("startup")
def on_startup() -> None:
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        existing = session.exec(select(ImageAsset).limit(1)).first()
        if existing:
            return
        session.add_all([ImageAsset(**payload.dict()) for payload in seed_payload()])
        session.commit()


@app.get("/health")
def health(session: Session = Depends(get_session)) -> dict[str, str | int]:
    total = session.exec(select(ImageAsset)).all()
    return {"status": "ok", "count": len(total)}


@app.get("/images", response_model=List[ImageRead])
def list_images(
    category: Optional[str] = None,
    limit: int = 50,
    session: Session = Depends(get_session),
) -> List[ImageAsset]:
    limit = max(1, min(limit, 200))
    query = select(ImageAsset)
    if category:
        query = query.where(ImageAsset.category == category)
    query = query.order_by(ImageAsset.id).limit(limit)
    return session.exec(query).all()


@app.get("/images/{slug}", response_model=ImageRead)
def get_image(slug: str, session: Session = Depends(get_session)) -> ImageAsset:
    image = session.exec(select(ImageAsset).where(ImageAsset.slug == slug)).first()
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")
    return image


@app.post("/images", response_model=ImageRead, status_code=201)
def create_image(payload: ImageCreate, session: Session = Depends(get_session)) -> ImageAsset:
    existing = session.exec(select(ImageAsset).where(ImageAsset.slug == payload.slug)).first()
    if existing:
        raise HTTPException(status_code=409, detail="Slug already exists")
    image = ImageAsset(**payload.dict())
    session.add(image)
    session.commit()
    session.refresh(image)
    return image
