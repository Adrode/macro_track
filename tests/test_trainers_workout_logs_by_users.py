def test_get_workout_log_valid_data(
    client,
    test_workout_log_first_user_1,
    test_first_user_first_trainer_connection_1,
    test_first_user,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}/log/{test_workout_log_first_user_1.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()["name"] ==  "Push"
    assert response.json()["start_time"] == "2026-12-01T10:00:00"
    assert response.json()["end_time"] == "2026-12-01T11:00:00"
    assert response.json()["duration"] == 3600.0
    assert len(response.json()["exercises"]) == 2
    exercise_names = set()
    sets_count = 0
    for exercise in response.json()["exercises"]:
        exercise_names.add(exercise["workout_log_exercise_name"])
        sets_count += len(exercise["sets"])
    assert "Push ups" in exercise_names and "Lat pulldowns" in exercise_names
    assert sets_count == 4


def test_get_workout_log_in_progress(
    client,
    test_workout_log_first_user_2,
    test_first_user_first_trainer_connection_1,
    test_first_user,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}/log/{test_workout_log_first_user_2.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()["end_time"] is None
    assert response.json()["duration"] is None
    assert response.json()["exercises"] == []


def test_get_workout_log_unauthorized(
    client,
    test_workout_log_first_user_1,
    test_first_user_first_trainer_connection_1,
    test_first_user,
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}/log/{test_workout_log_first_user_1.id}"
    )

    assert response.status_code == 401


def test_get_workout_log_connection_does_not_exist(
    client,
    test_workout_log_first_user_1,
    test_first_user,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}/log/{test_workout_log_first_user_1.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Connection not found"


def test_get_workout_log_workout_log_does_not_exist(
    client,
    test_first_user_first_trainer_connection_1,
    test_first_user,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}/log/0",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Workout log not found"


def test_get_workout_log_user_does_not_exist(
    client,
    test_workout_log_first_user_1,
    test_first_user_first_trainer_connection_1,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/0/log/{test_workout_log_first_user_1.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Connection not found"


def test_get_workout_log_pending_connection(
    client,
    test_workout_log_second_user_1,
    test_second_user_first_trainer_connection_2,
    test_second_user,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/{test_second_user.id}/log/{test_workout_log_second_user_1.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Connection not found"


def test_get_workout_log_owned_by_other_user(
    client,
    test_workout_log_second_user_1,
    test_first_user_first_trainer_connection_1,
    test_first_user,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}/log/{test_workout_log_second_user_1.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Workout log not found"


def test_get_workout_log_connection_belongs_to_another_trainer(
    client,
    test_first_user,
    test_first_user_second_trainer_connection_1,
    test_workout_log_first_user_1,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}/log/{test_workout_log_first_user_1.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Connection not found"


def test_get_workout_logs_connection_belongs_to_another_trainer(
    client,
    test_first_user,
    test_first_user_second_trainer_connection_1,
    test_workout_log_first_user_1,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Connection not found"


def test_get_workout_logs_by_user_valid_data(
    client,
    test_first_user_first_trainer_connection_1,
    test_first_user,
    test_workout_log_first_user_1,
    test_workout_log_first_user_2,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert len(response.json()) == 2

    workout_1_list_id = [i for i, element in enumerate(response.json()) if element["id"] == 1][0]
    workout_2_list_id = [i for i, element in enumerate(response.json()) if element["id"] == 2][0]
    
    assert response.json()[workout_1_list_id]["name"] == "Push"
    assert response.json()[workout_1_list_id]["start_time"] == "2026-12-01T10:00:00"
    assert response.json()[workout_1_list_id]["end_time"] == "2026-12-01T11:00:00"
    assert response.json()[workout_2_list_id]["name"] == "Pull"
    assert response.json()[workout_2_list_id]["start_time"] == "2026-12-02T10:00:00"
    assert response.json()[workout_2_list_id]["end_time"] == None


def test_get_workout_logs_by_user_unauthorized(
    client,
    test_first_user_first_trainer_connection_1,
    test_first_user,
    test_workout_log_first_user_1,
    test_workout_log_first_user_2
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}"
    )

    assert response.status_code == 401


def test_get_workout_logs_by_user_user_does_not_exist(
    client,
    test_first_user_first_trainer_connection_1,
    test_workout_log_first_user_1,
    test_workout_log_first_user_2,
    authenticate_first_trainer
):
    response = client.get(
        "/trainer/workout-log/user/0",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Connection not found"


def test_get_workout_logs_by_user_connection_does_not_exist(
    client,
    test_first_user,
    test_workout_log_first_user_1,
    test_workout_log_first_user_2,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Connection not found"


def test_get_workout_logs_by_user_workouts_does_not_exist(
    client,
    test_first_user_first_trainer_connection_1,
    test_first_user,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Workout logs not found"


def test_get_workout_logs_by_user_workouts_owned_by_other_user(
    client,
    test_first_user_first_trainer_connection_1,
    test_first_user,
    test_workout_log_second_user_1,
    test_workout_log_second_user_2,
    authenticate_first_trainer
):
    response = client.get(
        f"/trainer/workout-log/user/{test_first_user.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Workout logs not found"