from dataclasses import dataclass
from datetime import datetime


class OrderStatus:
    RESERVED = "RESERVED"
    REJECTED = "REJECTED"
    PRODUCING = "PRODUCING"
    CONFIRMED = "CONFIRMED"
    RELEASED = "RELEASED"


@dataclass
class Order:
    order_number: str
    sample_id: str
    customer_name: str
    quantity: int
    status: str


class OrderRepository:
    def __init__(self):
        self._orders = []

    def add(self, order: Order) -> None:
        self._orders.append(order)

    def all(self) -> list:
        return list(self._orders)

    def find_by_number(self, order_number: str) -> Order | None:
        for order in self._orders:
            if order.order_number == order_number:
                return order
        return None

    def find_by_sample_id(self, sample_id: str) -> list:
        return [order for order in self._orders if order.sample_id == sample_id]

    def generate_order_number(self, now: datetime | None = None) -> str:
        timestamp = now or datetime.now()
        return f"ORD-{timestamp.strftime('%Y%m%d-%H%M')}"
