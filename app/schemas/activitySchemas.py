from typing import List
from pydantic import BaseModel

class ActivityDetail(BaseModel):
    id: int
    name: str
    parent_id: int | None = None

    class Config:
        orm_mode = True

class ActivityList(BaseModel):
    count: int
    activities: List[ActivityDetail]
