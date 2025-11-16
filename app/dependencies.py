from fastapi import Depends
from sqlalchemy.orm import Session

from app.clients.database import get_db
from app.repositories import (
    OrganizationRepository,
    BuildingRepository,
    ActivityRepository,
)
from app.services.organizationService import OrganizationService
from app.services.buildingService import BuildingService
from app.services.activityService import ActivityService


def get_organization_service(db: Session = Depends(get_db)) -> OrganizationService:

    org_repo = OrganizationRepository(db)
    building_repo = BuildingRepository(db)
    activity_repo = ActivityRepository(db)

    return OrganizationService(
        organization_repo=org_repo,
        building_repo=building_repo,
        activity_repo=activity_repo
    )


def get_building_service(db: Session = Depends(get_db)) -> BuildingService:
    building_repo = BuildingRepository(db)

    return BuildingService(
        building_repo=building_repo
    )


def get_activity_service(db: Session = Depends(get_db)) -> ActivityService:
    activity_repo = ActivityRepository(db)

    return ActivityService(
        activity_repo=activity_repo,
    )