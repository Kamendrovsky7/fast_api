from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from models import Adverts
from schemas import CreateAdvert, UpdateAdvert, OutAdvert


async def create_ad(db: AsyncSession, ad: CreateAdvert):
    db_ad = models.Adverts(**ad.dict())
    db.add(db_ad)
    await db.commit()
    await db.refresh(db_ad)
    return db_ad


async def get_ad(db: AsyncSession, ad_id: int):
    result = await db.execute(select(models.Adverts).filter(models.Adverts.id == ad_id))
    return result.scalar_one_or_none()


async def delete_ad(db: AsyncSession, ad_id: int):
    ad = await get_ad(db, ad_id)
    if ad:
        await db.delete(ad)
        await db.commit()
    return ad


async def update_ad(db: AsyncSession, ad_id: int, ad_data: UpdateAdvert):
    ad = await get_ad(db, ad_id)
    if not ad:
        return None
    for key, value in ad_data.dict(exclude_unset=True).items():
        setattr(ad, key, value)
    await db.commit()
    await db.refresh(ad)
    return ad


async def search_ads(db: AsyncSession, **kwargs):
    query = select(models.Adverts)
    for key, value in kwargs.items():
        if hasattr(models.Adverts, key) and value:
            query = query.filter(getattr(models.Adverts, key).ilike(f"%{value}%"))
    result = await db.execute(query)
    return result.scalars().all()