from .orders_history_page import OrdersHistoryPage

class DashboardPage:
    def __init__(self, page):
        self.page = page

    def click_orders_button(self):
        self.page.get_by_role("button", name="ORDERS").click()
        order_history_page = OrdersHistoryPage(self.page)
        return order_history_page