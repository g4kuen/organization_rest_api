from sqlalchemy.orm import Session
from app.repositories import ActivityRepository


class ActivityService:
    def __init__(
            self,
            activity_repo: ActivityRepository):
        self.activity_repo = activity_repo

    def get_all_activities(self):
        return self.activity_repo.get_all()
