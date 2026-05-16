from unittest.mock import patch
import pytest
from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


def test_available_buns_count(database):
    assert len(database.available_buns()) == 3


def test_available_ingredients_count(database):
    assert len(database.available_ingredients()) == 6


@pytest.mark.parametrize(
    'index, name, price',
    [
        (0, 'black bun', 100),
        (1, 'white bun', 200),
        (2, 'red bun', 300),
    ],
)
def test_available_buns_content(database, index, name, price):
    bun = database.available_buns()[index]

    assert bun.get_name() == name
    assert bun.get_price() == price


@pytest.mark.parametrize(
    'index, ingredient_type, name, price',
    [
        (0, INGREDIENT_TYPE_SAUCE, 'hot sauce', 100),
        (1, INGREDIENT_TYPE_SAUCE, 'sour cream', 200),
        (2, INGREDIENT_TYPE_SAUCE, 'chili sauce', 300),
        (3, INGREDIENT_TYPE_FILLING, 'cutlet', 100),
        (4, INGREDIENT_TYPE_FILLING, 'dinosaur', 200),
        (5, INGREDIENT_TYPE_FILLING, 'sausage', 300),
    ],
)
def test_available_ingredients_content(database, index, ingredient_type, name, price):
    ingredient = database.available_ingredients()[index]

    assert ingredient.get_type() == ingredient_type
    assert ingredient.get_name() == name
    assert ingredient.get_price() == price


@patch('praktikum.database.Ingredient')
@patch('praktikum.database.Bun')
def test_database_initializes_buns_and_ingredients(mock_bun, mock_ingredient):

    Database()

    assert mock_bun.call_count == 3
    assert mock_ingredient.call_count == 6
