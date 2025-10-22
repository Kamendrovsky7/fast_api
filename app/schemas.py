from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class AdvertBase(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    author: Optional[str] = None

class CreateAdvert(AdvertBase):
    title: str
    price: float
    author: str

class UpdateAdvert(AdvertBase):
    pass

class OutAdvert(AdvertBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True