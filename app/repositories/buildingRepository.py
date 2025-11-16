from sqlalchemy.orm import Session
from models import Building


class BuildingRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, address: str, latitude: float, longitude: float):
        building = Building(address=address, latitude=latitude, longitude=longitude)
        self.db.add(building)
        self.db.commit()
        self.db.refresh(building)
        return building

    def get_all(self):
        return self.db.query(Building).all()

    def get_by_id(self, building_id: int):
        return self.db.query(Building).filter(Building.id == building_id).first()

    def update(self, building_id: int, address: str = None, latitude: float = None, longitude: float = None):
        building = self.get_by_id(building_id)
        if not building:
            return None
        if address:
            building.address = address
        if latitude:
            building.latitude = latitude
        if longitude:
            building.longitude = longitude
        self.db.commit()
        self.db.refresh(building)
        return building

    def delete(self, building_id: int):
        building = self.get_by_id(building_id)
        if not building:
            return None
        self.db.delete(building)
        self.db.commit()
        return building
