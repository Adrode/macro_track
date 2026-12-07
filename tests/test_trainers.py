def test_get_me_valid_authorized(client, authenticate_first_trainer):
    response = client.get(
        "/trainer/me",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()["username"] == "Trener Adrian"


def test_get_me_unauthorized(client):
    response = client.get(
        "/trainer/me"
    )

    assert response.status_code == 401