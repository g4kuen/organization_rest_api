from sqlalchemy.orm import Session
from app.repositories import BuildingRepository


class BuildingService:
    def __init__(
        self,
        building_repo: BuildingRepository):
        self.building_repo = building_repo

    def get_all_buildings(self):
        return self.building_repo.get_all()
