def test_create_product_valid_data(client, authenticate_first_trainer):
    response = client.post(
        "/trainer/products/",
        json={
            "category": "protein",
            "name": "Greek yoghurt",
            "kcal_per_100g": 90,
            "protein_per_100g": 20,
            "fat_per_100g": 1,
            "carbs_per_100g": 2
        },
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Greek yoghurt"


def test_create_product_negative_macro_values(client, authenticate_first_trainer):
    response = client.post(
        "/trainer/products/",
        json={
            "category": "protein",
            "name": "Greek yoghurt",
            "kcal_per_100g": -90,
            "protein_per_100g": -20,
            "fat_per_100g": -1,
            "carbs_per_100g": -2
        },
        headers=authenticate_first_trainer
    )

    assert response.status_code == 422


def test_create_product_invalid_category(client, authenticate_first_trainer):
    response = client.post(
        "/trainer/products/",
        json={
            "category": "kekw",
            "name": "Greek yoghurt",
            "kcal_per_100g": 90,
            "protein_per_100g": 20,
            "fat_per_100g": 1,
            "carbs_per_100g": 2
        },
        headers=authenticate_first_trainer
    )

    assert response.status_code == 422


def test_create_product_invalid_name(client, authenticate_first_trainer):
    response = client.post(
        "/trainer/products/",
        json={
            "category": "protein",
            "name": 15,
            "kcal_per_100g": 90,
            "protein_per_100g": 20,
            "fat_per_100g": 1,
            "carbs_per_100g": 2
        },
        headers=authenticate_first_trainer
    )

    assert response.status_code == 422


def test_create_product_invalid_macro_values(client, authenticate_first_trainer):
    response = client.post(
        "/trainer/products/",
        json={
            "category": "protein",
            "name": "Greek yoghurt",
            "kcal_per_100g": 90.5,
            "protein_per_100g": 20.5,
            "fat_per_100g": 1.5,
            "carbs_per_100g": 2.5
        },
        headers=authenticate_first_trainer
    )

    assert response.status_code == 422


def test_create_product_invalid_entry(client, authenticate_first_trainer):
    response = client.post(
        "/trainer/products/",
        json={
            "category": "protein",
            "name": "Greek yoghurt",
            "kcal_per_100g": 90
        },
        headers=authenticate_first_trainer
    )

    assert response.status_code == 422


def test_create_product_unauthorized(client, authenticate_first_trainer):
    response = client.post(
        "/trainer/products/",
        json={
            "category": "protein",
            "name": "Greek yoghurt",
            "kcal_per_100g": 90,
            "protein_per_100g": 20,
            "fat_per_100g": 1,
            "carbs_per_100g": 2
        },
    )

    assert response.status_code == 401


def test_get_product_valid_data(
    client,
    authenticate_first_trainer,
    test_product_first_trainer_1
):
    response = client.get(
        f"/trainer/products/{test_product_first_trainer_1.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Skyr yoghurt"
    assert response.json()["protein_per_100g"] == 20


def test_get_product_unauthorized(
    client,
    test_product_first_trainer_1
):
    response = client.get(
        f"/trainer/products/{test_product_first_trainer_1.id}"
    )

    assert response.status_code == 401


def test_get_product_owned_by_other_trainer(
    client,
    authenticate_second_trainer,
    test_product_first_trainer_1
):
    response = client.get(
        f"/trainer/products/{test_product_first_trainer_1.id}",
        headers=authenticate_second_trainer
    )

    assert response.status_code == 404


def test_get_product_public(
    client,
    authenticate_second_trainer,
    test_public_product
):
    response = client.get(
        f"/trainer/products/{test_public_product.id}",
        headers=authenticate_second_trainer
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Baton"


def test_get_product_does_not_exist(
    client,
    authenticate_second_trainer
):
    response = client.get(
        "/trainer/products/0",
        headers=authenticate_second_trainer
    )

    assert response.status_code == 404


def test_get_products_valid_data(
    client,
    authenticate_first_trainer,
    test_product_first_trainer_1,
    test_product_first_trainer_2,
    test_public_product
):
    response = client.get(
        "/trainer/products/",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert len(response.json()) == 3
    products_names = set()
    for product in response.json():
        products_names.add(product["name"])
    assert "Baton" in products_names
    assert "Skyr yoghurt" in products_names
    assert "Raspberries" in products_names


def test_get_products_unauthorized(
    client,
    test_product_first_trainer_1,
    test_product_first_trainer_2,
    test_public_product
):
    response = client.get(
        "/trainer/products/"
    )

    assert response.status_code == 401


def test_get_products_no_products(
    client,
    authenticate_first_trainer
):
    response = client.get(
        "/trainer/products/",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json() == []


def test_delete_product_valid_data(
    client,
    authenticate_first_trainer,
    test_product_first_trainer_1
):
    response = client.delete(
        f"/trainer/products/{test_product_first_trainer_1.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert str(test_product_first_trainer_1.id) in response.json()["detail"]

    response = client.get(
        f"/trainer/products/{test_product_first_trainer_1.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404


def test_delete_product_unauthorized(
    client,
    test_product_first_trainer_1
):
    response = client.delete(
        f"/trainer/products/{test_product_first_trainer_1.id}",
    )

    assert response.status_code == 401


def test_delete_product_public(
    client,
    authenticate_first_trainer,
    test_public_product
):
    response = client.delete(
        f"/trainer/products/{test_public_product.id}",
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404


def test_delete_product_owned_by_other_user(
    client,
    authenticate_second_trainer,
    test_product_first_trainer_1
):
    response = client.delete(
        f"/trainer/products/{test_product_first_trainer_1.id}",
        headers=authenticate_second_trainer
    )

    assert response.status_code == 404


def test_delete_product_does_not_exist(
    client,
    authenticate_second_trainer
):
    response = client.delete(
        "/trainer/products/0",
        headers=authenticate_second_trainer
    )

    assert response.status_code == 404


def test_patch_product_valid_data(
    client,
    authenticate_first_trainer,
    test_product_first_trainer_1
):
    response = client.patch(
        f"/trainer/products/{test_product_first_trainer_1.id}",
        json={
            "category": "fruits/vegetables",
            "name": "Papaya",
            "kcal_per_100g": 300,
            "protein_per_100g": 30,
            "fat_per_100g": 5,
            "carbs_per_100g": 50
        },
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Papaya"
    assert response.json()["category"] == "fruits/vegetables"
    assert response.json()["kcal_per_100g"] == 300
    assert response.json()["protein_per_100g"] == 30
    assert response.json()["fat_per_100g"] == 5
    assert response.json()["carbs_per_100g"] == 50


def test_patch_product_unauthorized(
    client,
    test_product_first_trainer_1
):
    response = client.patch(
        f"/trainer/products/{test_product_first_trainer_1.id}",
        json={
            "category": "fruits/vegetables",
            "name": "Papaya",
            "kcal_per_100g": 300
        }
    )

    assert response.status_code == 401


def test_patch_product_invalid_category(
    client,
    test_product_first_trainer_1,
    authenticate_first_trainer
):
    response = client.patch(
        f"/trainer/products/{test_product_first_trainer_1.id}",
        json={
            "category": "bananas",
            "name": "Papaya"
        },
        headers=authenticate_first_trainer
    )

    assert response.status_code == 422


def test_patch_product_invalid_kcal_value(
    client,
    test_product_first_trainer_1,
    authenticate_first_trainer
):
    response = client.patch(
        f"/trainer/products/{test_product_first_trainer_1.id}",
        json={
            "kcal_per_100g": "banana",
            "name": "Papaya"
        },
        headers=authenticate_first_trainer
    )

    assert response.status_code == 422


def test_patch_product_no_data(
    client,
    test_product_first_trainer_1,
    authenticate_first_trainer
):
    response = client.patch(
        f"/trainer/products/{test_product_first_trainer_1.id}",
        json={},
        headers=authenticate_first_trainer
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Skyr yoghurt"
    assert response.json()["category"] == "protein"
    assert response.json()["kcal_per_100g"] == 90
    assert response.json()["protein_per_100g"] == 20
    assert response.json()["fat_per_100g"] == 1
    assert response.json()["carbs_per_100g"] == 2


def test_patch_product_does_not_exist(
    client,
    authenticate_first_trainer
):
    response = client.patch(
        "/trainer/products/0",
        json={"name": "Papaya"},
        headers=authenticate_first_trainer
    )

    assert response.status_code == 404


def test_patch_product_owned_by_other_user(
    client,
    test_product_first_trainer_1,
    authenticate_second_trainer
):
    response = client.patch(
        f"/trainer/products/{test_product_first_trainer_1.id}",
        json={"name": "Papaya"},
        headers=authenticate_second_trainer
    )

    assert response.status_code == 404


def test_patch_product_public(
    client,
    test_public_product,
    authenticate_second_trainer
):
    response = client.patch(
        f"/trainer/products/{test_public_product.id}",
        json={"name": "Papaya"},
        headers=authenticate_second_trainer
    )

    assert response.status_code == 404


def test_patch_product_negative_macro_values(
    client,
    test_public_product,
    authenticate_second_trainer
):
    response = client.patch(
        f"/trainer/products/{test_public_product.id}",
        json={
            "name": "Papaya",
            "kcal_per_100g": -300,
            "protein_per_100g": -30,
            "fat_per_100g": -5,
            "carbs_per_100g": -50
        },
        headers=authenticate_second_trainer
    )

    assert response.status_code == 422