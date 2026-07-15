from app.models.order import OrderRepository
from app.models.sample import SampleRepository
from app.views.main_view import MainView
from app.views.order_view import OrderView
from app.views.sample_view import SampleView
from app.controllers.order_controller import OrderController
from app.controllers.sample_controller import SampleController


class MainController:
    def __init__(self):
        self.main_view = MainView()
        sample_repository = SampleRepository()
        order_repository = OrderRepository()
        self.sample_controller = SampleController(sample_repository, SampleView())
        self.order_controller = OrderController(order_repository, sample_repository, OrderView())

    def run(self) -> None:
        is_running = True
        while is_running:
            self.main_view.show_menu()
            choice = self.main_view.read_menu_choice()

            if choice == "1":
                self.sample_controller.register_sample()
            elif choice == "2":
                self.sample_controller.browse_samples()
            elif choice == "3":
                self.order_controller.reserve_order()
            elif choice == "4":
                self.main_view.show_goodbye()
                is_running = False
            else:
                self.main_view.show_unknown_choice()
