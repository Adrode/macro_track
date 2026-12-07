def test_trainer_register_valid_data(client):
    response = client.post(
        "/auth/trainer/register/",
        json={
            "email": "new_trainer@gmail.com",
            "username": "New Trainer Kekw",
            "password": "abcd"
        }
    )

    assert response.status_code == 200
    assert response.json()["email"] == "new_trainer@gmail.com"
    assert response.json()["username"] == "New Trainer Kekw"


def test_trainer_register_invalid_email(client):
    response = client.post(
        "/auth/trainer/register/",
        json={
            "email": "kappa",
            "username": "New Trainer Kekw",
            "password": "abcd"
        }
    )

    assert response.status_code == 422


def test_trainer_register_no_password(client):
    response = client.post(
        "/auth/trainer/register/",
        json={
            "email": "aw@gmail.com",
            "username": "New Trainer Kekw"
        }
    )

    assert response.status_code == 422


def test_trainer_register_empty_entry(client):
    response = client.post(
        "/auth/trainer/register/",
        json={}
    )

    assert response.status_code == 422


def test_trainer_register_duplicated_email(client):
    response1 = client.post(
        "/auth/trainer/register/",
        json={
            "email": "aw@gmail.com",
            "username": "New Trainer 1 Kekw",
            "password": "abcd"
        }
    )

    response2 = client.post(
        "/auth/trainer/register/",
        json={
            "email": "aw@gmail.com",
            "username": "New Trainer 2 Kekw",
            "password": "abcde"
        }
    )

    assert response1.status_code == 200
    assert response2.status_code == 400


def test_trainer_register_duplicated_username(client):
    response1 = client.post(
        "/auth/trainer/register/",
        json={
            "email": "aw1@gmail.com",
            "username": "New Trainer",
            "password": "abcd"
        }
    )

    response2 = client.post(
        "/auth/trainer/register/",
        json={
            "email": "aw2@gmail.com",
            "username": "New Trainer",
            "password": "abcde"
        }
    )

    assert response1.status_code == 200
    assert response2.status_code == 400


def test_trainer_login_valid_data(client, test_first_trainer):
    response = client.post(
        "/auth/trainer/login/",
        data={
            "username": test_first_trainer.email,
            "password": test_first_trainer.plain_password
        }
    )

    assert response.status_code == 200


def test_trainer_login_invalid_username(client, test_first_trainer):
    response = client.post(
        "/auth/trainer/login/",
        data={
            "username": test_first_trainer.username,
            "password": test_first_trainer.plain_password
        }
    )

    assert response.status_code == 401


def test_trainer_login_invalid_password(client, test_first_trainer):
    response = client.post(
        "/auth/trainer/login/",
        data={
            "username": test_first_trainer.email,
            "password": "kekw"
        }
    )

    assert response.status_code == 401


def test_trainer_login_invalid_password(client, test_first_trainer):
    response = client.post(
        "/auth/trainer/login/",
        data={
            "username": test_first_trainer.email,
            "password": "kekw"
        }
    )

    assert response.status_code == 401


def test_trainer_login_empty_entry(client, test_first_trainer):
    response = client.post(
        "/auth/trainer/login/",
        data={}
    )

    assert response.status_code == 422


def test_trainer_login_trainer_does_not_exist(client):
    response = client.post(
        "/auth/trainer/login/",
        data={
            "username": "kekw@gmail.com",
            "password": "kekw"
        }
    )

    assert response.status_code == 401