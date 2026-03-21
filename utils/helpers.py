import allure

from pages.main_page import MainPage
from utils.urls import Urls


def normalize_order_number(order_number):
    return order_number.replace("#", "").strip().lstrip("0")


@allure.step("Создание нового заказа")
def create_order(driver):
    main_page = MainPage(driver)
    driver.get(Urls.BASE_URL)
    main_page.add_ingredient_to_order()
    main_page.click_on_create_order_button()
    main_page.wait_for_order_number_visible()
    order_number = main_page.get_actual_order_number().strip()
    main_page.close_order_modal()
    main_page.wait_for_order_modal_closed()
    return order_number
