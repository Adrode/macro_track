import pytest
from datetime import datetime
from models.models import WorkoutLog, WorkoutLogExercise, WorkoutLogExerciseSet


@pytest.fixture()
def test_workout_log_first_user_1(
    db_session, test_first_user, test_training_plan_first_user_1
):
    training_unit_1 = test_training_plan_first_user_1.training_units[0]

    new_workout_log = WorkoutLog(
        name=training_unit_1.name,
        start_time=datetime.fromisoformat("2026-12-01T10:00:00+00:00"),
        end_time=datetime.fromisoformat("2026-12-01T11:00:00+00:00"),
        user_id=test_first_user.id,
    )

    db_session.add(new_workout_log)
    db_session.flush()
    db_session.refresh(new_workout_log)

    workout_log_exercise_1 = WorkoutLogExercise(
        exercise_name=training_unit_1.training_exercises[0].exercise.name,
        workout_log_id=new_workout_log.id,
        exercise_order=1,
    )
    workout_log_exercise_2 = WorkoutLogExercise(
        exercise_name=training_unit_1.training_exercises[1].exercise.name,
        workout_log_id=new_workout_log.id,
        exercise_order=2,
    )

    db_session.add(workout_log_exercise_1)
    db_session.add(workout_log_exercise_2)
    db_session.flush()
    db_session.refresh(workout_log_exercise_1)
    db_session.refresh(workout_log_exercise_2)

    workout_log_exercise_1_set_1 = WorkoutLogExerciseSet(
        workout_log_exercise_id=workout_log_exercise_1.id,
        set_order=1,
        planned_repetitions=training_unit_1.training_exercises[0].sets[0].repetitions,
        performed_repetitions=10,
        weight=20,
    )
    workout_log_exercise_1_set_2 = WorkoutLogExerciseSet(
        workout_log_exercise_id=workout_log_exercise_1.id,
        set_order=2,
        planned_repetitions=training_unit_1.training_exercises[0].sets[1].repetitions,
        performed_repetitions=9,
        weight=20,
    )

    workout_log_exercise_2_set_1 = WorkoutLogExerciseSet(
        workout_log_exercise_id=workout_log_exercise_2.id,
        set_order=1,
        planned_repetitions=training_unit_1.training_exercises[1].sets[0].repetitions,
        performed_repetitions=10,
        weight=50,
    )
    workout_log_exercise_2_set_2 = WorkoutLogExerciseSet(
        workout_log_exercise_id=workout_log_exercise_2.id,
        set_order=2,
        planned_repetitions=training_unit_1.training_exercises[1].sets[1].repetitions,
        performed_repetitions=9,
        weight=50,
    )
    db_session.add_all(
        [
            workout_log_exercise_1_set_1,
            workout_log_exercise_1_set_2,
            workout_log_exercise_2_set_1,
            workout_log_exercise_2_set_2,
        ]
    )
    db_session.commit()

    return new_workout_log


@pytest.fixture()
def test_workout_log_first_user_2(
    db_session, test_first_user, test_training_plan_first_user_1
):
    training_unit_2 = test_training_plan_first_user_1.training_units[1]
    new_workout_log = WorkoutLog(
        name=training_unit_2.name,
        start_time=datetime.fromisoformat("2026-12-02T10:00:00+00:00"),
        user_id=test_first_user.id,
    )

    db_session.add(new_workout_log)
    db_session.commit()
    return new_workout_log


@pytest.fixture()
def test_workout_log_second_user_1(
    db_session, test_second_user, test_training_plan_second_user_1
):
    training_unit_1 = test_training_plan_second_user_1.training_units[0]

    new_workout_log = WorkoutLog(
        name=training_unit_1.name,
        start_time=datetime.fromisoformat("2026-12-03T15:30:00+00:00"),
        user_id=test_second_user.id,
    )

    db_session.add(new_workout_log)
    db_session.flush()
    db_session.refresh(new_workout_log)

    workout_log_exercise_1 = WorkoutLogExercise(
        exercise_name=training_unit_1.training_exercises[0].exercise.name,
        workout_log_id=new_workout_log.id,
        exercise_order=1,
    )
    workout_log_exercise_2 = WorkoutLogExercise(
        exercise_name=training_unit_1.training_exercises[1].exercise.name,
        workout_log_id=new_workout_log.id,
        exercise_order=2,
    )

    db_session.add(workout_log_exercise_1)
    db_session.add(workout_log_exercise_2)
    db_session.flush()
    db_session.refresh(workout_log_exercise_1)
    db_session.refresh(workout_log_exercise_2)

    workout_log_exercise_1_set_1 = WorkoutLogExerciseSet(
        workout_log_exercise_id=workout_log_exercise_1.id,
        set_order=1,
        planned_repetitions=training_unit_1.training_exercises[0].sets[0].repetitions,
        performed_repetitions=0,
        weight=60,
    )
    workout_log_exercise_1_set_2 = WorkoutLogExerciseSet(
        workout_log_exercise_id=workout_log_exercise_1.id,
        set_order=2,
        planned_repetitions=training_unit_1.training_exercises[0].sets[1].repetitions,
        performed_repetitions=0,
        weight=60,
    )

    workout_log_exercise_2_set_1 = WorkoutLogExerciseSet(
        workout_log_exercise_id=workout_log_exercise_2.id,
        set_order=1,
        planned_repetitions=training_unit_1.training_exercises[1].sets[0].repetitions,
        performed_repetitions=10,
        weight=40,
    )
    workout_log_exercise_2_set_2 = WorkoutLogExerciseSet(
        workout_log_exercise_id=workout_log_exercise_2.id,
        set_order=2,
        planned_repetitions=training_unit_1.training_exercises[1].sets[1].repetitions,
        performed_repetitions=10,
        weight=40,
    )
    db_session.add_all(
        [
            workout_log_exercise_1_set_1,
            workout_log_exercise_1_set_2,
            workout_log_exercise_2_set_1,
            workout_log_exercise_2_set_2,
        ]
    )
    db_session.commit()

    return new_workout_log


@pytest.fixture()
def test_workout_log_second_user_2(
    db_session, test_second_user, test_training_plan_second_user_2
):
    training_unit_1 = test_training_plan_second_user_2.training_units[0]

    new_workout_log = WorkoutLog(
        name=training_unit_1.name,
        start_time=datetime.fromisoformat("2026-11-22T08:10:00+00:00"),
        end_time=datetime.fromisoformat("2026-11-25T09:20:00+00:00"),
        user_id=test_second_user.id,
    )

    db_session.add(new_workout_log)
    db_session.flush()
    db_session.refresh(new_workout_log)

    workout_log_exercise_1 = WorkoutLogExercise(
        exercise_name=training_unit_1.training_exercises[0].exercise.name,
        workout_log_id=new_workout_log.id,
        exercise_order=1,
    )

    db_session.add(workout_log_exercise_1)
    db_session.flush()
    db_session.refresh(workout_log_exercise_1)

    workout_log_exercise_1_set_1 = WorkoutLogExerciseSet(
        workout_log_exercise_id=workout_log_exercise_1.id,
        set_order=1,
        planned_repetitions=training_unit_1.training_exercises[0].sets[0].repetitions,
        performed_repetitions=12,
        weight=100,
    )
    workout_log_exercise_1_set_2 = WorkoutLogExerciseSet(
        workout_log_exercise_id=workout_log_exercise_1.id,
        set_order=2,
        planned_repetitions=training_unit_1.training_exercises[0].sets[1].repetitions,
        performed_repetitions=9,
        weight=100,
    )

    db_session.add_all(
        [
            workout_log_exercise_1_set_1,
            workout_log_exercise_1_set_2,
        ]
    )
    db_session.commit()

    return new_workout_log
