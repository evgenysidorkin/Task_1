import pytest
from unittest.mock import MagicMock
from praktikum.burger import Burger
from praktikum.database import Database


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def database():
    return Database()


@pytest.fixture
def mock_bun():
    bun = MagicMock()
    bun.get_name.return_value = 'black bun'
    bun.get_price.return_value = 100
    return bun


@pytest.fixture
def mock_sauce():
    ingredient = MagicMock()
    ingredient.get_type.return_value = 'SAUCE'
    ingredient.get_name.return_value = 'hot sauce'
    ingredient.get_price.return_value = 100
    return ingredient


@pytest.fixture
def mock_filling():
    ingredient = MagicMock()
    ingredient.get_type.return_value = 'FILLING'
    ingredient.get_name.return_value = 'cutlet'
    ingredient.get_price.return_value = 200
    return ingredient
