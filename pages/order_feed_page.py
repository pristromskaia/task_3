import allure


from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedLocators


class OrderFeedPage(BasePage):

    @allure.step("Нажатие на заказ")
    def click_on_order(self):
        self.click(OrderFeedLocators.FIRST_ORDER)

    @allure.step('Получение счетчика "Выполнено за все время"')
    def get_total_order_counter(self):
        return int(self.get_text_from_element(OrderFeedLocators.TOTAL_ORDER_COUNT))

    @allure.step('Получение счетчика "Выполнено за сегодня"')
    def get_daily_order_counter(self):
        return int(self.get_text_from_element(OrderFeedLocators.DAILY_ORDER_COUNT))

    @allure.step('Получение блока "В работе"')
    def get_in_work_order(self):
        return self.get_text_from_element(OrderFeedLocators.IN_WORK)

    @allure.step("Получении информации о выполненом заказе")
    def get_completed_order_status(self):
        return self.get_text_from_element(OrderFeedLocators.MODAL_ORDER)

    @allure.step('Получение информации о заказе на вкладке "История заказов"')
    def get_order_info_from_order_history(self):
        return self.get_text_from_element(OrderFeedLocators.ORDER_NUMBER_HISTORY)

    @allure.step("Получение номера первого заказа в ленте")
    def get_first_order_number_in_feed(self):
        return self.get_text_from_element(OrderFeedLocators.FIRST_ORDER_IN_FEED)

    @allure.step('Ожидание появления номера заказа в блоке "В работе"')
    def wait_for_order_number_in_work(self, order_number):
        self.wait.until(lambda driver: order_number in self.get_in_work_order())

    @allure.step("Получение списка номеров заказов в разделе 'В работе'")
    def get_in_work_order_numbers(self):
        elements = self.find_all(OrderFeedLocators.IN_WORK_ORDER_NUMBERS)
        numbers = []

        for element in elements:
            raw_text = element.text.strip()

            if not raw_text:
                continue

            normalized_number = raw_text.lstrip("0")

            if normalized_number:
                numbers.append(normalized_number)

        return numbers

    @allure.step('Ожидание увеличения счётчика "Выполнено за сегодня"')
    def wait_for_daily_counter_increase(self, previous_value):
        self.wait.until(lambda driver: self.get_daily_order_counter() > previous_value)

    @allure.step('Ожидание увеличения счётчика "Выполнено за всё время"')
    def wait_for_total_counter_increase(self, previous_value):
        self.wait.until(lambda driver: self.get_total_order_counter() > previous_value)
