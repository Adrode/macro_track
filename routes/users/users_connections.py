from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from models import models
from schemas import trainer_schemas
from utils.dependencies import session_dependency, current_user_dependency
from utils.exceptions import not_found_exc, bad_request_exc
from datetime import datetime, timezone

router = APIRouter()

@router.post("/{trainer_id}")
def send_invitation(
    trainer_id: int,
    session: session_dependency,
    current_user: current_user_dependency
):
    trainer = session.scalars(select(models.Trainer).where(models.Trainer.id == trainer_id)).first()
    valid_connection = session.scalars(select(models.TrainerUserConnection).where(
        models.TrainerUserConnection.user_id == current_user.id,
        models.TrainerUserConnection.status != "closed"
    )).all()

    if not trainer:
        raise not_found_exc()
    
    if valid_connection:
        raise bad_request_exc("This user already have a connection with a trainer.")

    new_connection = models.TrainerUserConnection(
        trainer_id=trainer_id,
        user_id=current_user.id,
        status="pending",
        created_at=datetime.now(timezone.utc)
    )

    session.add(new_connection)
    session.commit()
    session.refresh(new_connection)

    return {"detail": f"Invitation sent to {trainer.id} ID trainer"}

@router.get("/trainers", response_model=list[trainer_schemas.TrainerReponse])
def get_trainers(session: session_dependency, get_current_user: current_user_dependency):
    trainers = session.scalars(select(models.Trainer)).all()

    if not trainers:
        return []
    
    return trainers

@router.get("/", response_model=list[trainer_schemas.ListConnectionStatusWithTrainerResponse])
def list_connections(
    session: session_dependency,
    current_user: current_user_dependency
):
    connections = session.scalars(select(models.TrainerUserConnection).where(
        models.TrainerUserConnection.user_id == current_user.id
    )).all()

    if not connections:
        return []

    response = []
    for item in connections:
        response.append({
            "connection_id": item.id,
            "trainer_id": item.trainer_id,
            "trainer_username": item.trainer.username,
            "status": item.status,
            "created_at": item.created_at,
            "started_at": item.started_at,
            "finished_at": item.finished_at
        })
    
    order = {
        "pending": 0,
        "accepted": 1,
        "closed": 2
    }
    def order_key(item):
        return order[item["status"]]

    response.sort(key=order_key)

    return response
    
@router.patch("/{conn_id}", response_model=trainer_schemas.ListConnectionStatusWithTrainerResponse)
def close_connection(
    conn_id: int,
    session: session_dependency,
    current_user: current_user_dependency
):
    connection = session.scalars(select(models.TrainerUserConnection).where(
        models.TrainerUserConnection.id == conn_id,
        models.TrainerUserConnection.user_id == current_user.id
    )).first()

    if not connection:
        raise not_found_exc()
    if connection.status == "closed":
        raise bad_request_exc(f"Connection {connection.id} ID is already closed")
    
    connection.status = "closed"
    connection.finished_at = datetime.now(timezone.utc)
    session.commit()
    session.refresh(connection)

    response = {
        "connection_id": connection.id,
        "trainer_id": connection.trainer_id,
        "trainer_username": connection.trainer.username,
        "status": connection.status,
        "created_at": connection.created_at,
        "started_at": connection.started_at,
        "finished_at": connection.finished_at
    }

    return response