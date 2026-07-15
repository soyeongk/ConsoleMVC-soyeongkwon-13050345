from app.models.order import Order, OrderRepository, OrderStatus
from app.models.sample import SampleRepository
from app.views.order_view import OrderView


class OrderController:
    def __init__(
        self,
        order_repository: OrderRepository,
        sample_repository: SampleRepository,
        order_view: OrderView,
    ):
        self.order_repository = order_repository
        self.sample_repository = sample_repository
        self.order_view = order_view

    def reserve_order(self) -> None:
        self.order_view.show_order_menu()
        raw_input_values = self.order_view.read_new_order_input()

        sample = self.sample_repository.find_by_id(raw_input_values["sample_id"])
        if sample is None:
            self.order_view.show_order_error("존재하지 않는 시료 ID입니다.")
            return

        if not raw_input_values["customer_name"]:
            self.order_view.show_order_error("고객명은 비어 있을 수 없습니다.")
            return

        try:
            quantity = int(raw_input_values["quantity"])
        except ValueError:
            self.order_view.show_order_error("주문 수량은 숫자여야 합니다.")
            return

        if quantity <= 0:
            self.order_view.show_order_error("주문 수량은 1 이상이어야 합니다.")
            return

        status = OrderStatus.RESERVED if sample.stock_quantity >= quantity else OrderStatus.REJECTED

        order = Order(
            order_number=self.order_repository.generate_order_number(),
            sample_id=sample.sample_id,
            customer_name=raw_input_values["customer_name"],
            quantity=quantity,
            status=status,
        )
        self.order_repository.add(order)

        if status == OrderStatus.RESERVED:
            self.sample_repository.decrease_stock(sample.sample_id, quantity)

        self.order_view.show_order_success(order)
