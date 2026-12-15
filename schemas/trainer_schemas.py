from pydantic import BaseModel, EmailStr
from enum import Enum
from datetime import datetime

class StatusType(str, Enum):
    pendind="pending"
    accepted="accepted"
    closed="closed"

class ManageStatusType(str, Enum):
    accepted="accepted"
    closed="closed"

class TrainerReponse(BaseModel):
    id: int
    email: EmailStr
    username: str

class ListConnectionStatusResponse(BaseModel):
    connection_id: int
    user_id: int
    user_username: str
    status: StatusType
    created_at: datetime
    started_at: datetime | None
    finished_at: datetime | None

class ListConnectionStatusWithTrainerResponse(BaseModel):
    connection_id: int
    trainer_id: int
    trainer_username: str
    status: StatusType
    created_at: datetime
    started_at: datetime | None
    finished_at: datetime | None

class ManageConnection(BaseModel):
    manage: ManageStatusType