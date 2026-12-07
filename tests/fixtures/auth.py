import pytest


@pytest.fixture()
def authenticate_first_user(client, test_first_user):
    response = client.post(
        "/auth/user/login/",
        data={
            "username": test_first_user.email,
            "password": test_first_user.plain_password
        }
    )

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


@pytest.fixture()
def authenticate_second_user(client, test_second_user):
    response = client.post(
        "/auth/user/login/",
        data={
            "username": test_second_user.email,
            "password": test_second_user.plain_password
        }
    )

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


@pytest.fixture()
def authenticate_first_trainer(client, test_first_trainer):
    response = client.post(
        "/auth/trainer/login/",
        data={
            "username": test_first_trainer.email,
            "password": test_first_trainer.plain_password
        }
    )

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


@pytest.fixture()
def authenticate_second_trainer(client, test_second_trainer):
    response = client.post(
        "/auth/trainer/login/",
        data={
            "username": test_second_trainer.email,
            "password": test_second_trainer.plain_password
        }
    )

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}
