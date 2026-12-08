from types import SimpleNamespace
from api.controllers import Delivery


def test_quantity_boundary_10():
    order = [SimpleNamespace(quantity=10)]
    assert Delivery.calculate(order, 6) == 5.00


def test_distance_boundary_5():
    order = [SimpleNamespace(quantity=11)]
    assert Delivery.calculate(order, 5) == 5.00


def test_quantity_boundary_5():
    order = [SimpleNamespace(quantity=5)]
    assert Delivery.calculate(order, 4) == 2.50


def test_distance_boundary_3():
    order = [SimpleNamespace(quantity=6)]
    assert Delivery.calculate(order, 3) == 2.50


def test_empty_order():
    order = []
    assert Delivery.calculate(order, 6) == 2.50