from fastapi import (
    APIRouter,
    Depends,
    status
)

from sqlalchemy.orm import Session

from config.database import get_db
from schemas.task_schema import (
    TaskCreate,
    TaskUpdate,
    TaskResponse
)

from services.task_service import TaskService

from utils.dependencies import (
    get_current_user,
    get_current_admin
)

from models.user_model import User

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


@router.post(
    "",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED
)
def create_task(
    data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    service = TaskService(db)

    return service.create(
        data,
        current_user
    )


@router.get(
    "",
    response_model=list[TaskResponse]
)
def get_my_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    service = TaskService(db)

    return service.get_my_tasks(
        current_user
    )


@router.get(
    "/{task_id}",
    response_model=TaskResponse
)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    service = TaskService(db)

    return service.get_task_by_id(
        task_id,
        current_user
    )


@router.put(
    "/{task_id}",
    response_model=TaskResponse
)
def update_task(
    task_id: int,
    data: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    service = TaskService(db)

    return service.update(
        task_id,
        data,
        current_user
    )


@router.delete(
    "/{task_id}",
    status_code=status.HTTP_200_OK
)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    service = TaskService(db)

    service.delete(
        task_id,
        current_user
    )

    return {
        "message": "Tarea eliminada correctamente"
    }


@router.get(
    "/all",
    response_model=list[TaskResponse]
)
def get_all_tasks(
    db: Session = Depends(get_db),
    admin: User = Depends(
        get_current_admin
    )
):

    service = TaskService(db)

    return service.get_all_tasks()