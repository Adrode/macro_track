from datetime import datetime, timezone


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


def test_create_workout_training_plan_with_empty_units(
    client,
    authenticate_first_user
):
    response = client.post(
        "/user/training-plans/",
        json={
            "training_plan_name": "New TP",
            "training_units": []
        },
        headers=authenticate_first_user
    )

    assert response.status_code == 200
    assert response.json()["training_plan_name"] == "New TP"

    new_training_plan_id = response.json()["training_plan_id"]
    
    response = client.get(
        f"/user/training-plans/{new_training_plan_id}",
        headers=authenticate_first_user
    )

    assert response.status_code == 200
    assert response.json()["training_units"] == []

    training_plan_response = response.json()

    response = client.post(
        "/user/workout-log/",
        json={
            "training_plan_id": training_plan_response["training_plan_id"],
            "training_unit_id": 0
        },
        headers=authenticate_first_user
    )

    assert response.status_code == 404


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


def test_get_workout_log_valid_data(
    client,
    authenticate_second_user,
    test_workout_log_second_user_1
):
    response = client.get(
        f"/user/workout-log/{test_workout_log_second_user_1.id}",
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Pull and legs"
    assert len(response.json()["exercises"]) == 2
    assert response.json()["exercises"][0]["workout_log_exercise_name"] == "Pull ups"
    assert response.json()["exercises"][1]["workout_log_exercise_name"] == "Squats"
    assert len(response.json()["exercises"][0]["sets"]) == 2
    assert len(response.json()["exercises"][1]["sets"]) == 2


def test_get_workout_log_does_not_exist(
    client,
    authenticate_second_user
):
    response = client.get(
        "/user/workout-log/0",
        headers=authenticate_second_user
    )

    assert response.status_code == 404


def test_get_workout_log_unauthorized(
    client,
    test_workout_log_second_user_1
):
    response = client.get(
        f"/user/workout-log/{test_workout_log_second_user_1.id}"
    )

    assert response.status_code == 401


def test_get_workout_log_owned_by_other_user(
    client,
    authenticate_first_user,
    test_workout_log_second_user_1
):
    response = client.get(
        f"/user/workout-log/{test_workout_log_second_user_1.id}",
        headers=authenticate_first_user
    )

    assert response.status_code == 404

def test_get_workout_logs_valid_data(
    client,
    authenticate_second_user,
    test_workout_log_second_user_1,
    test_workout_log_second_user_2
):
    response = client.get(
        "/user/workout-log/",
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["name"] == "Pull and legs"
    assert response.json()[0]["start_time"] == "2026-12-03T15:30:00"
    assert response.json()[0]["end_time"] == None
    assert response.json()[1]["name"] == "Lower body"
    assert response.json()[1]["start_time"] == "2026-11-22T08:10:00"
    assert response.json()[1]["end_time"] == "2026-11-25T09:20:00"


def test_get_workout_logs_unauthorized(
    client,
    test_workout_log_second_user_1,
    test_workout_log_second_user_2
):
    response = client.get(
        "/user/workout-log/"
    )

    assert response.status_code == 401


def test_get_workout_logs_no_workouts(
    client,
    authenticate_first_user
):
    response = client.get(
        "/user/workout-log/",
        headers=authenticate_first_user
    )

    assert response.status_code == 200
    assert response.json() == []


def test_get_workout_logs_owned_by_other_user(
    client,
    authenticate_first_user,
    test_workout_log_second_user_1,
    test_workout_log_second_user_2
):
    response = client.get(
        "/user/workout-log/",
        headers=authenticate_first_user
    )

    assert response.status_code == 200
    assert response.json() == []


def test_delete_workout_log_valid_data(
    client,
    authenticate_second_user,
    test_workout_log_second_user_1
):
    response = client.delete(
        f"/user/workout-log/{test_workout_log_second_user_1.id}",
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert str(test_workout_log_second_user_1.id) in response.json()["detail"]

    response = client.get(
        f"/user/workout-log/{test_workout_log_second_user_1.id}",
        headers=authenticate_second_user
    )

    assert response.status_code == 404


def test_delete_workout_log_does_not_exist(
    client,
    authenticate_second_user
):
    response = client.delete(
        "/user/workout-log/0",
        headers=authenticate_second_user
    )

    assert response.status_code == 404


def test_delete_workout_log_unauthorized(
    client,
    test_workout_log_second_user_1
):
    response = client.delete(
        f"/user/workout-log/{test_workout_log_second_user_1.id}"
    )

    assert response.status_code == 401


def test_delete_workout_log_owned_by_other_user(
    client,
    authenticate_first_user,
    test_workout_log_second_user_1
):
    response = client.delete(
        f"/user/workout-log/{test_workout_log_second_user_1.id}",
        headers=authenticate_first_user
    )

    assert response.status_code == 404


def test_finish_workout_valid_data(
    client,
    authenticate_second_user,
    test_workout_log_second_user_1
):
    response = client.patch(
        f"/user/workout-log/finish/{test_workout_log_second_user_1.id}",
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert str(test_workout_log_second_user_1.id) in response.json()["detail"]

    response = client.get(
        f"/user/workout-log/{test_workout_log_second_user_1.id}",
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert response.json()["end_time"] is not None


def test_finish_workout_unauthorized(
    client,
    test_workout_log_second_user_1
):
    response = client.patch(
        f"/user/workout-log/finish/{test_workout_log_second_user_1.id}",
    )

    assert response.status_code == 401


def test_finish_workout_does_not_exist(
    client,
    authenticate_second_user
):
    response = client.patch(
        "/user/workout-log/finish/0",
        headers=authenticate_second_user
    )

    assert response.status_code == 404


def test_finish_workout_owned_by_other_user(
    client,
    authenticate_first_user,
    test_workout_log_second_user_1
):
    response = client.patch(
        f"/user/workout-log/finish/{test_workout_log_second_user_1.id}",
        headers=authenticate_first_user
    )

    assert response.status_code == 404


def test_finish_workout_already_finished(
    client,
    authenticate_second_user,
    test_workout_log_second_user_2
):
    response = client.patch(
        f"/user/workout-log/finish/{test_workout_log_second_user_2.id}",
        headers=authenticate_second_user
    )

    assert response.status_code == 400
    assert "Workout is already finished" in response.json()["detail"]


def test_add_repetitions_valid_data(
    client,
    authenticate_second_user,
    test_workout_log_second_user_1
):
    response = client.patch(
        f"/user/workout-log/{test_workout_log_second_user_1.id}/exercise/{test_workout_log_second_user_1.exercises[0].id}/set/{test_workout_log_second_user_1.exercises[0].sets[0].id}/",
        json={"performed_repetitions": 10},
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert response.json()["exercises"][0]["sets"][0]["performed_repetitions"] == 10


def test_add_repetitions_unauthorized(
    client,
    test_workout_log_second_user_1
):
    response = client.patch(
        f"/user/workout-log/{test_workout_log_second_user_1.id}/exercise/{test_workout_log_second_user_1.exercises[0].id}/set/{test_workout_log_second_user_1.exercises[0].sets[0].id}/",
        json={"performed_repetitions": 10}
    )

    assert response.status_code == 401


def test_add_repetitions_invalid_data(
    client,
    authenticate_second_user,
    test_workout_log_second_user_1
):
    response = client.patch(
        f"/user/workout-log/{test_workout_log_second_user_1.id}/exercise/{test_workout_log_second_user_1.exercises[0].id}/set/{test_workout_log_second_user_1.exercises[0].sets[0].id}/",
        json={"performed_repetitions": "kekw"},
        headers=authenticate_second_user
    )

    assert response.status_code == 422


def test_add_repetitions_negative_value(
    client,
    authenticate_second_user,
    test_workout_log_second_user_1
):
    response = client.patch(
        f"/user/workout-log/{test_workout_log_second_user_1.id}/exercise/{test_workout_log_second_user_1.exercises[0].id}/set/{test_workout_log_second_user_1.exercises[0].sets[0].id}/",
        json={"performed_repetitions": -1},
        headers=authenticate_second_user
    )

    assert response.status_code == 422


def test_add_repetitions_workout_does_not_exist(
    client,
    authenticate_second_user
):
    response = client.patch(
        f"/user/workout-log/0/exercise/0/set/0/",
        json={"performed_repetitions": 10},
        headers=authenticate_second_user
    )

    assert response.status_code == 404


def test_add_repetitions_workout_owned_by_other_user(
    client,
    authenticate_first_user,
    test_workout_log_second_user_1
):
    response = client.patch(
        f"/user/workout-log/{test_workout_log_second_user_1.id}/exercise/{test_workout_log_second_user_1.exercises[0].id}/set/{test_workout_log_second_user_1.exercises[0].sets[0].id}/",
        json={"performed_repetitions": 10},
        headers=authenticate_first_user
    )

    assert response.status_code == 404


def test_add_repetitions_workout_finished(
    client,
    authenticate_second_user,
    test_workout_log_second_user_2
):
    response = client.patch(
        f"/user/workout-log/{test_workout_log_second_user_2.id}/exercise/{test_workout_log_second_user_2.exercises[0].id}/set/{test_workout_log_second_user_2.exercises[0].sets[0].id}/",
        json={"performed_repetitions": 10},
        headers=authenticate_second_user
    )

    assert response.status_code == 400


def test_add_repetitions_data_from_other_training_plan(
    client,
    authenticate_second_user,
    test_workout_log_second_user_1,
    test_workout_log_second_user_2
):
    response = client.patch(
        f"/user/workout-log/{test_workout_log_second_user_1.id}/exercise/{test_workout_log_second_user_2.exercises[0].id}/set/{test_workout_log_second_user_2.exercises[0].sets[0].id}/",
        json={"performed_repetitions": 15},
        headers=authenticate_second_user
    )

    assert response.status_code == 404