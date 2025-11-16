from sqlalchemy.orm import Session
from models import Activity


class ActivityRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, name: str, parent_id: int = None):
        activity = Activity(name=name, parent_id=parent_id)
        self.db.add(activity)
        self.db.commit()
        self.db.refresh(activity)
        return activity

    def get_all(self):
        return self.db.query(Activity).all()

    def get_by_id(self, activity_id: int):
        return self.db.query(Activity).filter(Activity.id == activity_id).first()

    def update(self, activity_id: int, name: str = None, parent_id: int = None):
        activity = self.get_by_id(activity_id)
        if not activity:
            return None
        if name:
            activity.name = name
        if parent_id is not None:
            activity.parent_id = parent_id
        self.db.commit()
        self.db.refresh(activity)
        return activity

    def delete(self, activity_id: int):
        activity = self.get_by_id(activity_id)
        if not activity:
            return None
        self.db.delete(activity)
        self.db.commit()
        return activity

    def get_by_name_like(self, name: str):
        return self.db.query(Activity).filter(Activity.name.ilike(f"%{name}%")).first()

    def get_children(self, parent_id: int):
        return self.db.query(Activity).filter(Activity.parent_id == parent_id).all()
