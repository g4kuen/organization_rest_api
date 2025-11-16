from typing import List
from pydantic import BaseModel

class BuildingDetail(BaseModel):
    id: int
    address: str
    latitude: float
    longitude: float

    class Config:
        orm_mode = True

class BuildingList(BaseModel):
    count: int
    buildings: List[BuildingDetail]
