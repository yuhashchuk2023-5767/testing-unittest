import pytest
from app import OrderRepository, OrderService


def test_create_and_retrieve_order_integration():
    """Перевіряє повний ланцюжок: сервіс створює замовлення -> зберігає в репозиторій -> читає суму."""
    repo = OrderRepository()
    service = OrderService(repo)

    created = service.create_order("ORD-1", "Notebook", 25.5, 3)

    assert created["total"] == 76.5
    assert created["status"] == "created"
    assert service.get_order_total("ORD-1") == 76.5
    assert len(repo.list_all()) == 1


def test_multiple_orders_integration():
    """Перевіряє коректну роботу кількох замовлень через один репозиторій."""
    repo = OrderRepository()
    service = OrderService(repo)

    service.create_order("ORD-10", "Mouse", 15.0, 2)
    service.create_order("ORD-11", "Keyboard", 40.0, 1)

    assert len(repo.list_all()) == 2
    assert service.get_order_total("ORD-10") == 30.0
    assert service.get_order_total("ORD-11") == 40.0


def test_missing_order_raises_key_error():
    """Перевіряє взаємодію сервісу та порожнього репозиторію при запиті неіснуючого замовлення."""
    repo = OrderRepository()
    service = OrderService(repo)

    with pytest.raises(KeyError):
        service.get_order_total("NON-EXISTENT")


def test_invalid_order_data_not_saved():
    """Перевіряє, що некоректні дані не потрапляють у репозиторій."""
    repo = OrderRepository()
    service = OrderService(repo)

    with pytest.raises(ValueError):
        service.create_order("ORD-ERR", "Pen", -5.0, 2)

    assert repo.get_by_id("ORD-ERR") is None