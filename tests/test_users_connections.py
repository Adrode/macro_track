def test_send_invitation_valid_data(
    client,
    test_second_trainer,
    authenticate_second_user
):
    response = client.post(
        f"/user/connections/{test_second_trainer.id}",
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert str(test_second_trainer.id) in response.json()["detail"]

    response = client.get(
        "/user/connections/",
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["status"] == "pending"


def test_send_invitation_unauthorized(
    client,
    test_second_trainer
):
    response = client.post(
        f"/user/connections/{test_second_trainer.id}"
    )

    assert response.status_code == 401


def test_send_invitation_trainer_does_not_exist(
    client,
    authenticate_second_user
):
    response = client.post(
        "/user/connections/0",
        headers=authenticate_second_user
    )

    assert response.status_code == 404


def test_send_invitation_connection_already_exists(
    client,
    test_first_trainer,
    authenticate_first_user,
    test_first_user_first_trainer_connection_1
):
    response = client.post(
        f"/user/connections/{test_first_trainer.id}",
        headers=authenticate_first_user
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "This user already have a connection with a trainer."


def test_get_trainers_valid_data(
    client,
    test_first_trainer,
    test_second_trainer,
    authenticate_second_user
):
    response = client.get(
        "/user/connections/trainers/",
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert len(response.json()) == 2
    trainer_usernames = []
    for trainer_response in response.json():
        trainer_usernames.append(trainer_response["username"])
    assert "Trener Adrian" in trainer_usernames
    assert "Trener Inna" in trainer_usernames


def test_get_trainers_unauthorized(
    client,
    test_first_trainer,
    test_second_trainer
):
    response = client.get(
        "/user/connections/trainers/"
    )

    assert response.status_code == 401


def test_get_trainers_does_not_exist(
    client,
    authenticate_second_user
):
    response = client.get(
        "/user/connections/trainers/",
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert response.json() == []


def test_list_connections_valid_data(
    client,
    test_first_user_first_trainer_connection_1,
    test_first_user_first_trainer_connection_2,
    authenticate_first_user
):
    response = client.get(
        "/user/connections/",
        headers=authenticate_first_user
    )

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["trainer_id"] == 1
    assert response.json()[0]["status"] == "accepted"
    assert response.json()[1]["trainer_id"] == 1
    assert response.json()[1]["status"] == "closed"


def test_list_connections_unauthorized(
    client,
    test_first_user_first_trainer_connection_1,
    test_first_user_first_trainer_connection_2
):
    response = client.get(
        "/user/connections/"
    )

    assert response.status_code == 401


def test_list_connections_does_not_exist(
    client,
    authenticate_first_user
):
    response = client.get(
        "/user/connections/",
        headers=authenticate_first_user
    )

    assert response.status_code == 200
    assert response.json() == []


def test_list_connections_owned_by_other_user(
    client,
    test_first_user_first_trainer_connection_1,
    test_first_user_first_trainer_connection_2,
    authenticate_second_user
):
    response = client.get(
        "/user/connections/",
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert response.json() == []


def test_close_connection_valid_data(
    client,
    test_first_user_first_trainer_connection_1,
    authenticate_first_user
):
    response = client.get(
        "/user/connections/",
        headers=authenticate_first_user
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["status"] == "accepted"
    
    response = client.patch(
        f"/user/connections/{test_first_user_first_trainer_connection_1.id}",
        headers=authenticate_first_user
    )

    assert response.status_code == 200
    
    response = client.get(
        "/user/connections/",
        headers=authenticate_first_user
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["status"] == "closed"


def test_close_connection_pending_status(
    client,
    test_second_trainer,
    authenticate_second_user
):
    response = client.post(
        f"/user/connections/{test_second_trainer.id}",
        headers=authenticate_second_user
    )

    assert response.status_code == 200

    response = client.get(
        "/user/connections/",
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["status"] == "pending"

    new_connection_id = response.json()[0]["connection_id"]
    
    response = client.patch(
        f"/user/connections/{new_connection_id}",
        headers=authenticate_second_user
    )

    assert response.status_code == 200

    response = client.get(
        "/user/connections/",
        headers=authenticate_second_user
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["status"] == "closed"


def test_close_connection_unauthorized(
    client,
    test_first_user_first_trainer_connection_1
):
    response = client.patch(
        f"/user/connections/{test_first_user_first_trainer_connection_1.id}"
    )

    assert response.status_code == 401


def test_close_connection_already_closed(
    client,
    test_first_user_first_trainer_connection_2,
    authenticate_first_user
):
    response = client.patch(
        f"/user/connections/{test_first_user_first_trainer_connection_2.id}",
        headers=authenticate_first_user
    )

    assert response.status_code == 400
    assert response.json()["detail"] == f"Connection {test_first_user_first_trainer_connection_2.id} ID is already closed"


def test_close_connection_does_not_exist(
    client,
    authenticate_first_user
):
    response = client.patch(
        "/user/connections/0",
        headers=authenticate_first_user
    )

    assert response.status_code == 404


def test_close_connection_owned_by_other_user(
    client,
    test_first_user_first_trainer_connection_1,
    authenticate_second_user
):
    response = client.patch(
        f"/user/connections/{test_first_user_first_trainer_connection_1.id}",
        headers=authenticate_second_user
    )

    assert response.status_code == 404