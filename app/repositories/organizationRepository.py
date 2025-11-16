from sqlalchemy.orm import Session
from models import Organization, Activity


class OrganizationRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, org_id: int):
        return self.db.query(Organization).filter(Organization.id == org_id).first()

    def get_by_building(self, building_id: int):
        return self.db.query(Organization).filter(Organization.building_id == building_id).all()

    def get_by_building_ids(self, building_ids: list[int]):
        if not building_ids:
            return []
        return self.db.query(Organization).filter(Organization.building_id.in_(building_ids)).all()

    def get_by_activity_ids(self, activity_ids: list[int]):
        if not activity_ids:
            return []
        return (
            self.db.query(Organization)
            .join(Organization.activities)
            .filter(Activity.id.in_(activity_ids))
            .distinct()
            .all()
        )

    def get_by_name_like(self, name: str):
        return self.db.query(Organization).filter(Organization.name.ilike(f"%{name}%")).all()
