from typing import List, Optional
from app.repositories import OrganizationRepository, BuildingRepository, ActivityRepository
from models import Organization, Building, Activity
from math import radians, cos, sin, sqrt, atan2


class OrganizationService:
    def __init__(
        self,
        organization_repo: OrganizationRepository,
        building_repo: BuildingRepository,
        activity_repo: ActivityRepository
    ):
        self.organization_repo = organization_repo
        self.building_repo = building_repo
        self.activity_repo = activity_repo

    def get_organizations_by_building(self, building_id: int) -> List[Organization]:
        return self.organization_repo.get_by_building(building_id)

    def get_organizations_by_activity(self, activity_id: int) -> List[Organization]:
        activity = self.activity_repo.get_by_id(activity_id)
        if not activity:
            return []
        activity_ids = self._collect_activity_children(activity, depth=3)
        return self.organization_repo.get_by_activity_ids(activity_ids)

    def get_organizations_in_radius(self, lat: float, lon: float, radius_km: float) -> List[Organization]:
        buildings = self.building_repo.get_all()
        nearby_buildings = [
            b.id for b in buildings
            if self._distance(lat, lon, b.latitude, b.longitude) <= radius_km
        ]
        return self.organization_repo.get_by_building_ids(nearby_buildings)

    def get_organizations_in_bbox(self, min_lat, max_lat, min_lon, max_lon):
        buildings = self.building_repo.get_all()
        building_ids = [
            b.id for b in buildings
            if min_lat <= b.latitude <= max_lat and min_lon <= b.longitude <= max_lon
        ]
        return self.organization_repo.get_by_building_ids(building_ids)

    def get_all_buildings(self) -> List[Building]:
        return self.building_repo.get_all()

    def get_organization_info(self, org_id: int) -> Optional[Organization]:
        return self.organization_repo.get_by_id(org_id)

    def search_organizations_by_activity_name(self, name: str) -> List[Organization]:
        activity = self.activity_repo.get_by_name_like(name)
        if not activity:
            return []
        activity_ids = self._collect_activity_children(activity, depth=3)
        return self.organization_repo.get_by_activity_ids(activity_ids)

    def search_organizations_by_name(self, name: str) -> List[Organization]:
        return self.organization_repo.get_by_name_like(name)

    def _collect_activity_children(self, activity: Activity, depth: int) -> List[int]:
        ids = [activity.id]
        if depth <= 1:
            return ids
        children = self.activity_repo.get_children(activity.id)
        for child in children:
            ids.extend(self._collect_activity_children(child, depth - 1))
        return ids

    def _distance(self, lat1, lon1, lat2, lon2):
        R = 6371.0
        lat1_r, lon1_r = radians(lat1), radians(lon1)
        lat2_r, lon2_r = radians(lat2), radians(lon2)
        dlon = lon2_r - lon1_r
        dlat = lat2_r - lat1_r
        a = sin(dlat / 2) ** 2 + cos(lat1_r) * cos(lat2_r) * sin(dlon / 2) ** 2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))
        return R * c
