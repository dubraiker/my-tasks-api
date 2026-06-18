from sqlalchemy.orm import Session
from models.task_model import Task


class TaskRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, task):

        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)

        return task

    def get_all_by_user(
        self,
        user_id: int
    ):

        return (
            self.db.query(Task)
            .filter(Task.owner_id == user_id)
            .all()
        )

    def get_by_id(
        self,
        task_id: int
    ):

        return (
            self.db.query(Task)
            .filter(Task.id == task_id)
            .first()
        )

    def get_all(self):

        return self.db.query(Task).all()

    def update(self):
        self.db.commit()

    def delete(self, task):
        self.db.delete(task)
        self.db.commit()