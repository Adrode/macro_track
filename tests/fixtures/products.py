import pytest
from models.models import Product


@pytest.fixture()
def test_public_product(db_session):
    product = Product(
        category="carbs",
        name="Baton",
        kcal_per_100g=150,
        protein_per_100g=20,
        fat_per_100g=5,
        carbs_per_100g=45,
        user_id=None,
        trainer_id=None
    )

    db_session.add(product)
    db_session.commit()
    db_session.refresh(product)

    return product


@pytest.fixture()
def test_first_product_first_user(db_session, test_first_user):
    product = Product(
        category="carbs",
        name="Pierogies",
        kcal_per_100g=150,
        protein_per_100g=20,
        fat_per_100g=5,
        carbs_per_100g=45,
        user_id=test_first_user.id,
        trainer_id=None
    )

    db_session.add(product)
    db_session.commit()
    db_session.refresh(product)

    return product


@pytest.fixture()
def test_second_product_second_user(db_session, test_second_user):
    product = Product(
        category="carbs",
        name="Macaronis",
        kcal_per_100g=350,
        protein_per_100g=10,
        fat_per_100g=10,
        carbs_per_100g=60,
        user_id=test_second_user.id,
        trainer_id=None
    )

    db_session.add(product)
    db_session.commit()
    db_session.refresh(product)

    return product


@pytest.fixture()
def test_product_first_trainer_1(db_session, test_first_trainer):
    product = Product(
        category="protein",
        name="Skyr yoghurt",
        kcal_per_100g=90,
        protein_per_100g=20,
        fat_per_100g=1,
        carbs_per_100g=2,
        user_id=None,
        trainer_id=test_first_trainer.id
    )

    db_session.add(product)
    db_session.commit()
    db_session.refresh(product)

    return product


@pytest.fixture()
def test_product_first_trainer_2(db_session, test_first_trainer):
    product = Product(
        category="carbs",
        name="Raspberries",
        kcal_per_100g=170,
        protein_per_100g=2,
        fat_per_100g=1,
        carbs_per_100g=40,
        user_id=None,
        trainer_id=test_first_trainer.id
    )

    db_session.add(product)
    db_session.commit()
    db_session.refresh(product)

    return product


@pytest.fixture()
def test_product_second_trainer_1(db_session, test_second_trainer):
    product = Product(
        category="fat",
        name="Butter",
        kcal_per_100g=350,
        protein_per_100g=1,
        fat_per_100g=40,
        carbs_per_100g=0,
        user_id=None,
        trainer_id=test_second_trainer.id
    )

    db_session.add(product)
    db_session.commit()
    db_session.refresh(product)

    return product


@pytest.fixture()
def test_product_second_trainer_1(db_session, test_second_trainer):
    product = Product(
        category="fruits/vegetables",
        name="Orange",
        kcal_per_100g=150,
        protein_per_100g=1,
        fat_per_100g=35,
        carbs_per_100g=0,
        user_id=None,
        trainer_id=test_second_trainer.id
    )

    db_session.add(product)
    db_session.commit()
    db_session.refresh(product)

    return product