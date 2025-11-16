from typing import Optional

from fastapi import APIRouter, Depends, Query, HTTPException

from app.services.organizationService import OrganizationService
from app.schemas.buildingSchemas import BuildingList
from app.dependencies import get_organization_service
from app.schemas.organizationSchemas import (
    OrganizationList,
    OrganizationDetail,
    OrganizationSearchResponse
)


router = APIRouter(prefix="/organizations", tags=["Organizations"])


@router.get("/by_building/{building_id}", response_model=OrganizationList)
def get_organizations_by_building(
    building_id: int,
    service: OrganizationService = Depends(get_organization_service)
):
    orgs = service.get_organizations_by_building(building_id)
    return {"count": len(orgs), "organizations": orgs}


@router.get("/by_activity/{activity_id}", response_model=OrganizationList)
def get_organizations_by_activity(
    activity_id: int,
    service: OrganizationService = Depends(get_organization_service)
):
    orgs = service.get_organizations_by_activity(activity_id)
    return {"count": len(orgs), "organizations": orgs}


@router.get("/by_location", response_model=OrganizationList)
def get_organizations_by_location(
    lat: float = Query(..., description="Широта центра поиска"),
    lon: float = Query(..., description="Долгота центра поиска"),
    radius: Optional[float] = Query(None, description="Радиус поиска (км)"),
    min_lat: Optional[float] = None,
    max_lat: Optional[float] = None,
    min_lon: Optional[float] = None,
    max_lon: Optional[float] = None,
    service: OrganizationService = Depends(get_organization_service)
):

    if radius is not None:
        orgs = service.get_organizations_in_radius(lat, lon, radius)
        return {"count": len(orgs), "organizations": orgs}

    if all([min_lat, max_lat, min_lon, max_lon]):
        orgs = service.get_organizations_in_bbox(min_lat, max_lat, min_lon, max_lon)
        return {"count": len(orgs), "organizations": orgs}

    raise HTTPException(
        status_code=400,
        detail="Передайте radius или min_lat/max_lat/min_lon/max_lon"
    )


@router.get("/buildings", response_model=BuildingList)
def get_all_buildings(
    service: OrganizationService = Depends(get_organization_service)
):
    buildings = service.get_all_buildings()
    return {"count": len(buildings), "buildings": buildings}


@router.get("/{organization_id}", response_model=OrganizationDetail)
def get_organization_by_id(
    organization_id: int,
    service: OrganizationService = Depends(get_organization_service)
):
    org = service.get_organization_info(organization_id)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    return org


@router.get("/search/by_activity/{activity_name}", response_model=OrganizationSearchResponse)
def search_organizations_by_activity_name(
    activity_name: str,
    service: OrganizationService = Depends(get_organization_service)
):
    orgs = service.search_organizations_by_activity_name(activity_name)
    return {"query": activity_name, "count": len(orgs), "organizations": orgs}


@router.get("/search/by_name", response_model=OrganizationSearchResponse)
def search_organization_by_name(
    name: str = Query(..., description="Название или часть названия организации"),
    service: OrganizationService = Depends(get_organization_service)
):
    orgs = service.search_organizations_by_name(name)
    return {"query": name, "count": len(orgs), "organizations": orgs}
