from types import SimpleNamespace
from api.controllers import Total


def test_total_with_delivery_and_tax():
    # Arrange
    order = [
        SimpleNamespace(
            quantity=2,
            item=SimpleNamespace(price=10.00)
        ),
        SimpleNamespace(
            quantity=1,
            item=SimpleNamespace(price=4.00)
        )
    ]
    delivery_fee = 4.00

    # Act
    total = Total.calculate(order, delivery_fee)

    # Assert
    assert total == 30.31


def test_total_empty_order():
    # Arrange
    order = []
    delivery_fee = 0

    # Act
    total = Total.calculate(order, delivery_fee)

    # Assert
    assert total == 0