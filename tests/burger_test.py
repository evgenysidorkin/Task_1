import pytest
from praktikum.burger import Burger


def test_set_buns(burger, mock_bun):
    
    burger.set_buns(mock_bun)

    assert burger.bun is mock_bun


def test_add_ingredient(burger, mock_sauce):
    
    burger.add_ingredient(mock_sauce)

    assert burger.ingredients == [mock_sauce]


def test_remove_ingredient(burger, mock_sauce, mock_filling):
    
    burger.add_ingredient(mock_sauce)
    burger.add_ingredient(mock_filling)

    burger.remove_ingredient(0)

    assert burger.ingredients == [mock_filling]


def test_move_ingredient(burger, mock_sauce, mock_filling):
    
    burger.add_ingredient(mock_sauce)
    burger.add_ingredient(mock_filling)

    burger.move_ingredient(0, 1)

    assert burger.ingredients == [mock_filling, mock_sauce]


@pytest.mark.parametrize(
    'bun_price, ingredients_prices, expected_price',
    [
        (100, [], 200),           # только булка: 100 * 2
        (100, [100], 300),        # булка + один ингредиент
        (100, [100, 200], 500),   # булка + два ингредиента
        (200, [50, 50], 500),     # другая цена булки
    ],
)
def test_get_price(burger, mock_bun, bun_price, ingredients_prices, expected_price):
    
    mock_bun.get_price.return_value = bun_price
    burger.set_buns(mock_bun)

    for price in ingredients_prices:
        ingredient = type('Ingredient', (), {})()
        ingredient.get_price = lambda p=price: p
        burger.add_ingredient(ingredient)

    assert burger.get_price() == expected_price


def test_get_receipt(burger, mock_bun, mock_sauce, mock_filling):
    
    burger.set_buns(mock_bun)
    burger.add_ingredient(mock_sauce)
    burger.add_ingredient(mock_filling)

    receipt = burger.get_receipt()

    assert receipt == (
        '(==== black bun ====)\n'
        '= sauce hot sauce =\n'
        '= filling cutlet =\n'
        '(==== black bun ====)\n'
        '\n'
        'Price: 500'
    )
