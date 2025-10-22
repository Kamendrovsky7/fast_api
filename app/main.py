from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from models import Adverts
from crud import create_ad, get_ad, delete_ad, update_ad, search_ads
from schemas import CreateAdvert, OutAdvert, UpdateAdvert
from database import get_db, engine, Base

app = FastAPI(title="Adverts Table v.1.01")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.post("/adverts", response_model=OutAdvert)
async def create_ad(ad: CreateAdvert, db: AsyncSession = Depends(get_db)):
    return await crud.create_ad(db, ad)


@app.get("/adverts/{ad_id}", response_model=OutAdvert)
async def get_ad(ad_id: int, db: AsyncSession = Depends(get_db)):
    ad = await crud.get_ad(db, ad_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advert has not found")
    return ad


@app.patch("/adverts/{ad_id}", response_model=OutAdvert)
async def update_ad(ad_id: int, ad_data: UpdateAdvert, db: AsyncSession = Depends(get_db)):
    ad = await crud.update_ad(db, ad_id, ad_data)
    if not ad:
        raise HTTPException(status_code=404, detail="Advert has not found")
    return ad


@app.delete("/adverts/{ad_id}")
async def delete_ad(ad_id: int, db: AsyncSession = Depends(get_db)):
    ad = await crud.delete_ad(db, ad_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Adverts has not found")
    return {"detail": "Adverts has succesfully deleted"}


@app.get("/advers", response_model=list[OutAdvert])
async def search_ads(
    title: str = None,
    author: str = None,
    description: str = None,
    db: AsyncSession = Depends(get_db)
):
    return await crud.search_ads(db, title=title, author=author, description=description)