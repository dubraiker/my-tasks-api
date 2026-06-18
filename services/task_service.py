from fastapi import (
    HTTPException,
    status
)

from models.task_model import Task
from repositories.task_repository import TaskRepository


class TaskService:

    def __init__(self, db):
        self.repository = TaskRepository(db)

    def create(
        self,
        data,
        current_user
    ):

        task = Task(
            title=data.title,
            description=data.description,
            priority=data.priority,
            status="pending",
            owner_id=current_user.id
        )

        return self.repository.create(task)

    def get_my_tasks(
        self,
        current_user
    ):
        return self.repository.get_all_by_user(
            current_user.id
        )

    def get_task_by_id(
        self,
        task_id: int,
        current_user
    ):

        task = self.repository.get_by_id(task_id)

        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="La tarea no fue encontrada"
            )

        if task.owner_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="No tiene permisos para esta tarea"
            )

        return task

    def update(
        self,
        task_id: int,
        data,
        current_user
    ):

        task = self.get_task_by_id(
            task_id,
            current_user
        )

        # Regla:
        # pending -> done ❌
        if (
            task.status == "pending"
            and data.status == "done"
        ):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="La tarea debe pasar primero por in_progress"
            )

        if data.title is not None:
            task.title = data.title

        if data.description is not None:
            task.description = data.description

        if data.priority is not None:
            task.priority = data.priority

        if data.status is not None:
            task.status = data.status

        self.repository.update()

        return task

    def delete(
        self,
        task_id: int,
        current_user
    ):

        task = self.get_task_by_id(
            task_id,
            current_user
        )

        self.repository.delete(task)

    def get_all_tasks(self):
        return self.repository.get_all()