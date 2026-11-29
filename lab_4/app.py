"""
Модуль для демонстрації інтеграційного тестування:
взаємодія сховища даних (Repository) та бізнес-логіки замовлень (OrderService).
"""


class OrderRepository:
    """Просте сховище замовлень у пам'яті."""

    def __init__(self):
        self._orders: dict[str, dict] = {}

    def save(self, order: dict) -> dict:
        order_id = order["id"]
        self._orders[order_id] = order
        return order

    def get_by_id(self, order_id: str) -> dict | None:
        return self._orders.get(order_id)

    def list_all(self) -> list[dict]:
        return list(self._orders.values())


class OrderService:
    """Сервіс роботи із замовленнями, який спирається на OrderRepository."""

    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def create_order(self, order_id: str, item: str, price: float, quantity: int) -> dict:
        if price <= 0 or quantity <= 0:
            raise ValueError("Ціна та кількість мають бути більшими за нуль")

        total = round(price * quantity, 2)
        order = {
            "id": order_id,
            "item": item,
            "price": price,
            "quantity": quantity,
            "total": total,
            "status": "created",
        }
        return self.repository.save(order)

    def get_order_total(self, order_id: str) -> float:
        order = self.repository.get_by_id(order_id)
        if not order:
            raise KeyError(f"Замовлення {order_id} не знайдено")
        return order["total"]