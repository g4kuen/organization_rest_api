from typing import List, Optional
from pydantic import BaseModel

from app.schemas.activitySchemas import ActivityDetail


class PhoneSimple(BaseModel):
    phone_number: str

    class Config:
        orm_mode = True


class OrganizationDetail(BaseModel):
    id: int
    name: str
    building_id: Optional[int]
    activities: List[ActivityDetail] = []
    phones: List[PhoneSimple] = []

    class Config:
        orm_mode = True


class OrganizationList(BaseModel):
    count: int
    organizations: List[OrganizationDetail]


class OrganizationSearchResponse(BaseModel):
    query: str
    count: int
    organizations: List[OrganizationDetail]


