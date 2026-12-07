import pytest
from uuid import uuid4
from models.models import Trainer
from authentication.pwd_hash import hash_password


@pytest.fixture()
def test_first_trainer(db_session):
    password = "fakehash"
    
    trainer = Trainer(
        email=f"trener-1-{uuid4()}@gmail.com",
        username="Trener Adrian",
        hashed_password=hash_password(password)
    )

    db_session.add(trainer)
    db_session.commit()
    db_session.refresh(trainer)

    trainer.plain_password = password

    return trainer


@pytest.fixture()
def test_second_trainer(db_session):
    password = "fakehash"
    
    trainer = Trainer(
        email=f"trener-2-{uuid4()}@gmail.com",
        username="Trener Inna",
        hashed_password=hash_password(password)
    )

    db_session.add(trainer)
    db_session.commit()
    db_session.refresh(trainer)

    trainer.plain_password = password

    return trainer