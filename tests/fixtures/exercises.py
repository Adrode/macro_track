import pytest
from models.models import Exercise


@pytest.fixture()
def test_exercise_first_user_1(db_session, test_first_user):
    exercise = Exercise(
        name="Push ups",
        main_muscles=["chest", "triceps"],
        side_muscles=["front_delts"],
        description="Basic push-ups",
        user_id=test_first_user.id,
        trainer_id=None,
    )

    db_session.add(exercise)
    db_session.commit()
    db_session.refresh(exercise)

    return exercise


@pytest.fixture()
def test_exercise_first_user_2(db_session, test_first_user):
    exercise = Exercise(
        name="Lat pulldowns",
        main_muscles=["lats"],
        side_muscles=["biceps"],
        user_id=test_first_user.id,
        trainer_id=None,
    )

    db_session.add(exercise)
    db_session.commit()
    db_session.refresh(exercise)

    return exercise


@pytest.fixture()
def test_exercise_first_user_3(db_session, test_first_user):
    exercise = Exercise(
        name="Leg extensions",
        main_muscles=["quads"],
        side_muscles=[],
        description="Leg extensions on machine",
        user_id=test_first_user.id,
        trainer_id=None,
    )

    db_session.add(exercise)
    db_session.commit()
    db_session.refresh(exercise)

    return exercise


@pytest.fixture()
def test_exercise_second_user_1(db_session, test_second_user):
    exercise = Exercise(
        name="Pull ups",
        main_muscles=["lats", "biceps"],
        side_muscles=[],
        user_id=test_second_user.id,
        trainer_id=None,
    )

    db_session.add(exercise)
    db_session.commit()
    db_session.refresh(exercise)

    return exercise


@pytest.fixture()
def test_exercise_second_user_2(db_session, test_second_user):
    exercise = Exercise(
        name="Squats",
        main_muscles=["glutes", "hamstrings"],
        side_muscles=["quads"],
        user_id=test_second_user.id,
        trainer_id=None,
    )

    db_session.add(exercise)
    db_session.commit()
    db_session.refresh(exercise)

    return exercise


@pytest.fixture()
def test_exercise_public(db_session):
    exercise = Exercise(
        name="Deadlift",
        main_muscles=["hamstrings", "glutes", "lower_back", "upper_back"],
        side_muscles=["quads"],
        user_id=None,
        trainer_id=None,
    )

    db_session.add(exercise)
    db_session.commit()
    db_session.refresh(exercise)

    return exercise


@pytest.fixture()
def test_exercise_first_trainer_1(db_session, test_first_trainer):
    exercise = Exercise(
        name="Trainer Exercise 1 - Romanian deadlift",
        main_muscles=["hamstrings"],
        side_muscles=[],
        user_id=None,
        trainer_id=test_first_trainer.id,
    )

    db_session.add(exercise)
    db_session.commit()
    db_session.refresh(exercise)

    return exercise


@pytest.fixture()
def test_exercise_first_trainer_2(db_session, test_first_trainer):
    exercise = Exercise(
        name="Trainer Exercise 2 - HiggaJigga",
        main_muscles=["biceps"],
        side_muscles=["glutes"],
        user_id=None,
        trainer_id=test_first_trainer.id,
    )

    db_session.add(exercise)
    db_session.commit()
    db_session.refresh(exercise)

    return exercise


@pytest.fixture()
def test_exercise_second_trainer_1(db_session, test_second_trainer):
    exercise = Exercise(
        name="Trainer Exercise 1 - HippidyHop",
        main_muscles=["quads"],
        side_muscles=[],
        description="Hippdy hoppidy, I'll take the property",
        user_id=None,
        trainer_id=test_second_trainer.id,
    )

    db_session.add(exercise)
    db_session.commit()
    db_session.refresh(exercise)

    return exercise


@pytest.fixture()
def test_exercise_second_trainer_2(db_session, test_second_trainer):
    exercise = Exercise(
        name="Trainer Exercise 2 - Leg extensions",
        main_muscles=["quads"],
        side_muscles=[],
        user_id=None,
        trainer_id=test_second_trainer.id,
    )

    db_session.add(exercise)
    db_session.commit()
    db_session.refresh(exercise)

    return exercise