from datetime import datetime, timezone

def test_list_connections_valid_data(
    client,
    test_first_user_first_trainer_connection_1,
    test_first_user_first_trainer_connection_2,
    test_second_user_first_trainer_connection_1,
    test_second_user_first_trainer_connection_2,
    authenticate_first_trainer
):  
    response = client.get(
        "/trainer/connections/",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert len(response.json()) == 4
    assert response.json()[0]["status"] == "pending"
    assert response.json()[0]["connection_id"] == test_second_user_first_trainer_connection_2.id
    assert response.json()[1]["status"] == "accepted"
    assert response.json()[1]["connection_id"] == test_first_user_first_trainer_connection_1.id
    assert response.json()[2]["status"] == "closed"
    assert response.json()[3]["status"] == "closed"


def test_list_connections_unauthorized(
    client,
    test_first_user_first_trainer_connection_1,
    test_first_user_first_trainer_connection_2,
    test_second_user_first_trainer_connection_1,
    test_second_user_first_trainer_connection_2
):
    response = client.get(
        "/trainer/connections/"
    )

    assert response.status_code == 401


def test_list_connections_does_not_exist(
    client,
    authenticate_second_trainer
):
    response = client.get(
        "/trainer/connections/",
        headers=authenticate_second_trainer
    )

    assert response.status_code == 200
    assert response.json() == []


def test_list_connections_owned_by_other_trainer(
    client,
    test_first_user_first_trainer_connection_1,
    test_first_user_first_trainer_connection_2,
    test_second_user_first_trainer_connection_1,
    test_second_user_first_trainer_connection_2,
    authenticate_second_trainer
):
    response = client.get(
        "/trainer/connections/",
        headers=authenticate_second_trainer
    )

    assert response.status_code == 200
    assert response.json() == []


def test_manage_invitation_accept_valid_data(
    client,
    test_second_user_first_trainer_connection_2,
    authenticate_first_trainer
):
    response = client.get(
        "/trainer/connections/",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()[0]["status"] == "pending"
    assert response.json()[0]["started_at"] == None
    assert response.json()[0]["finished_at"] == None

    datetime_before_response = datetime.now(timezone.utc)
    
    response = client.patch(
        f"/trainer/connections/{test_second_user_first_trainer_connection_2.id}/manage/",
        json={"manage": "accepted"},
        headers=authenticate_first_trainer
    )

    datetime_after_response = datetime.now(timezone.utc)

    assert response.status_code == 200
    assert response.json()["status"] == "accepted"
    assert datetime.fromisoformat(response.json()["started_at"]).replace(tzinfo=timezone.utc) >= datetime_before_response
    assert datetime.fromisoformat(response.json()["started_at"]).replace(tzinfo=timezone.utc) <= datetime_after_response
    assert response.json()["finished_at"] == None


def test_manage_invitation_close_from_pending_valid_data(
    client,
    test_second_user_first_trainer_connection_2,
    authenticate_first_trainer
):
    response = client.get(
        "/trainer/connections/",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()[0]["status"] == "pending"
    assert response.json()[0]["started_at"] == None
    assert response.json()[0]["finished_at"] == None
    
    response = client.patch(
        f"/trainer/connections/{test_second_user_first_trainer_connection_2.id}/manage/",
        json={"manage": "closed"},
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()["status"] == "closed"
    assert response.json()["started_at"] == None
    assert response.json()["finished_at"] != None


def test_manage_invitation_close_from_accepted_valid_data(
    client,
    test_first_user_first_trainer_connection_1,
    authenticate_first_trainer
):
    response = client.get(
        "/trainer/connections/",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()[0]["status"] == "accepted"
    assert response.json()[0]["started_at"] != None
    assert response.json()[0]["finished_at"] == None
    
    response = client.patch(
        f"/trainer/connections/{test_first_user_first_trainer_connection_1.id}/manage/",
        json={"manage": "closed"},
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()["status"] == "closed"
    assert response.json()["started_at"] != None
    assert response.json()["finished_at"] != None


def test_manage_invitation_accept_already_accepted(
    client,
    test_first_user_first_trainer_connection_1,
    authenticate_first_trainer
):
    response = client.patch(
        f"/trainer/connections/{test_first_user_first_trainer_connection_1.id}/manage/",
        json={"manage": "accepted"},
        headers=authenticate_first_trainer
    )

    assert response.status_code == 400
    assert response.json()["detail"] == f"Connection {test_first_user_first_trainer_connection_1.id} ID is already accepted."


def test_manage_invitation_accept_already_closed(
    client,
    test_second_user_first_trainer_connection_1,
    authenticate_first_trainer
):
    response = client.patch(
        f"/trainer/connections/{test_second_user_first_trainer_connection_1.id}/manage/",
        json={"manage": "accepted"},
        headers=authenticate_first_trainer
    )

    assert response.status_code == 400
    assert response.json()["detail"] == f"Connection {test_second_user_first_trainer_connection_1.id} ID is already closed. You can't reopen a closed connection."


def test_manage_invitation_close_already_closed(
    client,
    test_second_user_first_trainer_connection_1,
    authenticate_first_trainer
):
    response = client.patch(
        f"/trainer/connections/{test_second_user_first_trainer_connection_1.id}/manage/",
        json={"manage": "closed"},
        headers=authenticate_first_trainer
    )

    assert response.status_code == 400
    assert response.json()["detail"] == f"Connection {test_second_user_first_trainer_connection_1.id} ID is already closed."


def test_manage_invitation_invalid_data(
    client,
    test_second_user_first_trainer_connection_2,
    authenticate_first_trainer
):
    response = client.patch(
        f"/trainer/connections/{test_second_user_first_trainer_connection_2.id}/manage/",
        json={"manage": 500},
        headers=authenticate_first_trainer
    )

    assert response.status_code == 422


def test_manage_invitation_no_data(
    client,
    test_second_user_first_trainer_connection_2,
    authenticate_first_trainer
):
    response = client.patch(
        f"/trainer/connections/{test_second_user_first_trainer_connection_2.id}/manage/",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 422


def test_manage_invitation_unauthorized(
    client,
    test_second_user_first_trainer_connection_2,
):
    response = client.patch(
        f"/trainer/connections/{test_second_user_first_trainer_connection_2.id}/manage/",
        json={"manage": "accepted"}
    )

    assert response.status_code == 401


def test_manage_invitation_does_not_exist(
    client,
    authenticate_first_trainer
):
    response = client.patch(
        "/trainer/connections/0/manage/",
        json={"manage": "accepted"},
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404


def test_manage_invitation_owned_by_other_user(
    client,
    test_second_user_first_trainer_connection_2,
    authenticate_second_trainer
):
    response = client.patch(
        f"/trainer/connections/{test_second_user_first_trainer_connection_2.id}/manage/",
        json={"manage": "accepted"},
        headers=authenticate_second_trainer
    )

    assert response.status_code == 404