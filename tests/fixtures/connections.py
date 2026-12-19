import pytest
from datetime import datetime
from models.models import TrainerUserConnection


@pytest.fixture()
def test_first_user_first_trainer_connection_1(
    db_session,
    test_first_user,
    test_first_trainer
):
    connection = TrainerUserConnection(
        trainer_id=test_first_trainer.id,
        user_id=test_first_user.id,
        status="accepted",
        created_at=datetime.fromisoformat("2026-12-14T15:00:00+00:00"),
        started_at=datetime.fromisoformat("2026-12-14T15:30:00+00:00"),
        finished_at=None
    )

    db_session.add(connection)
    db_session.commit()
    db_session.refresh(connection)

    return connection



@pytest.fixture()
def test_first_user_first_trainer_connection_2(
    db_session,
    test_first_user,
    test_first_trainer
):
    connection = TrainerUserConnection(
        trainer_id=test_first_trainer.id,
        user_id=test_first_user.id,
        status="closed",
        created_at=datetime.fromisoformat("2026-12-05T09:00:00+00:00"),
        started_at=datetime.fromisoformat("2026-12-05T09:05:00+00:00"),
        finished_at=datetime.fromisoformat("2026-12-05T09:40:00+00:00")
    )

    db_session.add(connection)
    db_session.commit()
    db_session.refresh(connection)

    return connection


@pytest.fixture()
def test_second_user_first_trainer_connection_1(
    db_session,
    test_second_user,
    test_first_trainer
):
    connection = TrainerUserConnection(
        trainer_id=test_first_trainer.id,
        user_id=test_second_user.id,
        status="closed",
        created_at=datetime.fromisoformat("2026-12-10T10:25:00+00:00"),
        started_at=datetime.fromisoformat("2026-12-11T15:45:00+00:00"),
        finished_at=datetime.fromisoformat("2026-12-14T10:00:00+00:00")
    )

    db_session.add(connection)
    db_session.commit()
    db_session.refresh(connection)

    return connection


@pytest.fixture()
def test_second_user_first_trainer_connection_2(
    db_session,
    test_second_user,
    test_first_trainer
):
    connection = TrainerUserConnection(
        trainer_id=test_first_trainer.id,
        user_id=test_second_user.id,
        status="pending",
        created_at=datetime.fromisoformat("2026-11-15T10:00:00+00:00"),
        started_at=None,
        finished_at=None
    )

    db_session.add(connection)
    db_session.commit()
    db_session.refresh(connection)

    return connection


@pytest.fixture()
def test_first_user_second_trainer_connection_1(
    db_session,
    test_first_user,
    test_second_trainer
):
    connection = TrainerUserConnection(
        trainer_id=test_second_trainer.id,
        user_id=test_first_user.id,
        status="accepted",
        created_at=datetime.fromisoformat("2026-12-15T10:00:00+00:00"),
        started_at=datetime.fromisoformat("2026-12-15T10:15:00+00:00"),
        finished_at=None
    )

    db_session.add(connection)
    db_session.commit()
    db_session.refresh(connection)

    return connection