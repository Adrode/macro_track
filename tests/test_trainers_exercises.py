def test_create_exercise_valid_data(client, authenticate_first_trainer):
    response = client.post(
        "/trainer/exercises/",
        json={
            "name": "Hip thrusts",
            "main_muscles": ["glutes"],
            "side_muscles": []
        },
        headers=authenticate_first_trainer,
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Hip thrusts"
    assert response.json()["main_muscles"] == ["glutes"]
    assert response.json()["side_muscles"] == []
    assert response.json()["description"] == None


def test_create_exercise_invalid_data(client, authenticate_first_trainer):
    response = client.post(
        "/trainer/exercises/",
        json={
            "name": 5,
            "main_muscles": 10,
            "side_muscles": "glutes"
        },
        headers=authenticate_first_trainer,
    )

    assert response.status_code == 422


def test_create_exercise_unauthorized(client):
    response = client.post(
        "/trainer/exercises/",
        json={
            "name": "Cool exercise",
            "main_muscles": ["biceps"],
            "side_muscles": ["triceps"],
        },
    )

    assert response.status_code == 401


def test_create_exercise_no_data(client, authenticate_first_trainer):
    response = client.post(
        "/trainer/exercises/",
        json={},
        headers=authenticate_first_trainer,
    )

    assert response.status_code == 422


def test_get_exercise_valid_data(
    client, authenticate_first_trainer, test_exercise_first_trainer_1
):
    response = client.get(
        f"/trainer/exercises/{test_exercise_first_trainer_1.id}",
        headers=authenticate_first_trainer,
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Trainer Exercise 1 - Romanian deadlift"


def test_get_exercise_check_public(
    client, authenticate_first_trainer, test_exercise_public
):
    response = client.get(
        f"/trainer/exercises/{test_exercise_public.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Deadlift"


def test_get_exercise_does_not_exist(client, authenticate_first_trainer):
    response = client.get(
        "/trainer/exercises/0",
        headers=authenticate_first_trainer,
    )

    assert response.status_code == 404


def test_get_exercise_owned_by_other_trainer(
    client, authenticate_first_trainer, test_exercise_second_trainer_1
):
    response = client.get(
        f"/trainer/exercises/{test_exercise_second_trainer_1.id}",
        headers=authenticate_first_trainer,
    )

    assert response.status_code == 404

    response = client.get(
        "/trainer/exercises/",
        headers=authenticate_first_trainer
    )

    assert response.json() == []


def test_get_exercises_valid_data(
    client,
    authenticate_second_trainer,
    test_exercise_second_trainer_1,
    test_exercise_second_trainer_2,
    test_exercise_public,
):
    response = client.get(
        "/trainer/exercises/",
        headers=authenticate_second_trainer
    )

    exercises_names = ["Trainer Exercise 1 - HippidyHop", "Trainer Exercise 2 - Leg extensions", "Deadlift"]
    for item in response.json():
        assert item["name"] in exercises_names
    assert response.status_code == 200
    assert len(response.json()) == 3


def test_get_exercises_no_items(client, authenticate_second_trainer):
    response = client.get(
        "/trainer/exercises/",
        headers=authenticate_second_trainer
    )

    assert response.status_code == 200
    assert response.json() == []


def test_get_exercises_unauthorized(client):
    response = client.get("/trainer/exercises/")

    assert response.status_code == 401


def test_delete_exercise_valid_data(
    client,
    authenticate_second_trainer,
    test_exercise_second_trainer_1,
    test_exercise_second_trainer_2,
):
    response = client.get(
        f"/trainer/exercises/",
        headers=authenticate_second_trainer
    )

    assert response.status_code == 200
    assert len(response.json()) == 2

    response = client.delete(
        f"/trainer/exercises/{test_exercise_second_trainer_1.id}",
        headers=authenticate_second_trainer,
    )

    assert response.status_code == 200

    response = client.get(
        f"/trainer/exercises/",
        headers=authenticate_second_trainer
    )

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_delete_exercise_owned_by_other_trainer(
    client, authenticate_second_trainer, test_exercise_first_trainer_1
):
    response = client.delete(
        f"/trainer/exercises/{test_exercise_first_trainer_1.id}",
        headers=authenticate_second_trainer,
    )

    assert response.status_code == 404


def test_delete_exercise_does_not_exist(
    client, authenticate_second_trainer, test_exercise_second_trainer_1
):
    response = client.delete(
        "/trainer/exercises/0",
        headers=authenticate_second_trainer
    )

    assert response.status_code == 404


def test_delete_exercise_unauthorized(client, test_exercise_first_trainer_1):
    response = client.delete(
        f"/trainer/exercises/{test_exercise_first_trainer_1.id}"
    )

    assert response.status_code == 401


def test_delete_exercise_public(client, authenticate_first_trainer, test_exercise_public):
    response = client.delete(
        f"/trainer/exercises/{test_exercise_public.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404

    response = client.get(
        "/trainer/exercises/",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Deadlift"


def test_patch_exercise_valid_data(
    client, authenticate_first_trainer, test_exercise_first_trainer_1
):
    response = client.patch(
        f"/trainer/exercises/{test_exercise_first_trainer_1.id}",
        json={
            "name": "Kappa",
            "main_muscles": ["triceps"],
            "side_muscles": ["biceps"],
            "description": None
        },
        headers=authenticate_first_trainer,
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Kappa"
    assert response.json()["description"] == None
    assert response.json()["main_muscles"] == ["triceps"]
    assert response.json()["side_muscles"] == ["biceps"]


def test_patch_exercise_no_data(
    client, authenticate_first_trainer, test_exercise_first_trainer_1
):
    response1 = client.patch(
        f"/trainer/exercises/{test_exercise_first_trainer_1.id}",
        json={},
        headers=authenticate_first_trainer,
    )

    assert response1.status_code == 200
    assert response1.json()["name"] == "Trainer Exercise 1 - Romanian deadlift"

    response2 = client.get(
        f"/trainer/exercises/{test_exercise_first_trainer_1.id}",
        headers=authenticate_first_trainer,
    )

    assert response2.status_code == 200
    assert response2.json()["name"] == "Trainer Exercise 1 - Romanian deadlift"

    assert response1.json() == response2.json()


def test_patch_exercise_invalid_data(
    client, authenticate_first_trainer, test_exercise_first_trainer_1
):
    response1 = client.patch(
        f"/trainer/exercises/{test_exercise_first_trainer_1.id}",
        json={"name": 15, "age": "200"},
        headers=authenticate_first_trainer,
    )

    assert response1.status_code == 422


def test_patch_exercise_unauthorized(client, test_exercise_first_trainer_1):
    response1 = client.patch(
        f"/trainer/exercises/{test_exercise_first_trainer_1.id}",
        json={
            "name": "Kappa",
            "side_muscles": ["biceps"]
        },
    )

    assert response1.status_code == 401


def test_patch_exercise_owned_by_other_trainer(
    client, authenticate_second_trainer, test_exercise_first_trainer_1
):
    response1 = client.patch(
        f"/trainer/exercises/{test_exercise_first_trainer_1.id}",
        json={
            "name": "Kappa",
            "side_muslces": ["biceps"]
        },
        headers=authenticate_second_trainer,
    )

    assert response1.status_code == 404


def test_patch_exercise_does_not_exist(client, authenticate_second_trainer):
    response1 = client.patch(
        "/trainer/exercises/0",
        json={
            "name": "Kappa",
            "side_muslces": ["biceps"]
        },
        headers=authenticate_second_trainer,
    )

    assert response1.status_code == 404


def test_patch_exercise_public(client, authenticate_first_trainer, test_exercise_public):
    response1 = client.patch(
        f"/trainer/exercises/{test_exercise_public.id}",
        json={
            "name": "Kappa",
            "side_muslces": ["biceps"]
        },
        headers=authenticate_first_trainer
    )

    assert response1.status_code == 404