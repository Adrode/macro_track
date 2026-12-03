def test_create_workout_valid_data(
    client,
    authenticate_first_user,
    test_training_plan_first_user_1
):
    response = client.post(
        "/user/workout-log/",
        json={
            "training_plan_id": test_training_plan_first_user_1.id,
            "training_unit_id": test_training_plan_first_user_1.training_units[0].id
        },
        headers=authenticate_first_user
    )

    exercise_names = set()
    sets_counter = 0
    performed_reps = set()
    for exercise in response.json()["exercises"]:
        exercise_names.add(exercise["workout_log_exercise_name"])
        for exercise_set in exercise["sets"]:
            sets_counter += 1
            performed_reps.add(exercise_set["performed_repetitions"])

    assert response.status_code == 200
    assert response.json()["name"] == "Push"
    assert len(response.json()["exercises"]) == 2
    assert "Lat pulldowns" in exercise_names
    assert "Push ups" in exercise_names
    assert sets_counter == 4
    assert 0 in performed_reps and len(performed_reps) == 1


def test_create_workout_unauthorized(
    client,
    test_training_plan_first_user_1
):
    response = client.post(
        "/user/workout-log/",
        json={
            "training_plan_id": test_training_plan_first_user_1.id,
            "training_unit_id": test_training_plan_first_user_1.training_units[0].id
        }
    )

    assert response.status_code == 401


def test_create_workout_unit_does_not_exist(
    client,
    authenticate_first_user,
    test_training_plan_first_user_1
):
    response = client.post(
        "/user/workout-log/",
        json={
            "training_plan_id": test_training_plan_first_user_1.id,
            "training_unit_id": 0
        },
        headers=authenticate_first_user
    )

    assert response.status_code == 404


def test_create_workout_training_plan_does_not_exist(
    client,
    authenticate_first_user,
):
    response = client.post(
        "/user/workout-log/",
        json={
            "training_plan_id": 0,
            "training_unit_id": 0
        },
        headers=authenticate_first_user
    )

    assert response.status_code == 404


def test_create_workout_invalid_data(
    client,
    authenticate_first_user,
    test_training_plan_first_user_1
):
    response = client.post(
        "/user/workout-log/",
        json={
            "training_plan_id": "kekw"
        },
        headers=authenticate_first_user
    )

    assert response.status_code == 422


def test_create_workout_training_plan_owned_by_other_user(
    client,
    authenticate_second_user,
    test_training_plan_first_user_1
):
    response = client.post(
        "/user/workout-log/",
        json={
            "training_plan_id": test_training_plan_first_user_1.id,
            "training_unit_id": test_training_plan_first_user_1.training_units[0].id
        },
        headers=authenticate_second_user
    )

    assert response.status_code == 404