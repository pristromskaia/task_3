import allure


from utils.urls import Urls
from utils.data import generate_email
from pages.reset_password_page import ResetPasswordPage


class TestResetPasswordPage:
    @allure.title(
        'Проверка перехода на страницу восстановления по кнопку "Востановить пароль"'
    )
    def test_open_forgot_password_page(self, driver):
        driver.get(Urls.LOGIN_URL)
        page = ResetPasswordPage(driver)
        page.click_on_reset_password_button()
        assert page.get_current_url() == Urls.FORGOT_PASSWORD_URL

    @allure.title("Проверка ввода почты и клика по кнопке восстановить")
    def test_recover_password_by_email(self, driver):
        driver.get(Urls.FORGOT_PASSWORD_URL)
        page = ResetPasswordPage(driver)
        page.enter_email(generate_email())
        page.click_on_reset_button()
        assert page.get_current_url() == Urls.FORGOT_PASSWORD_URL

    @allure.title(
        "Проверка, что клик по кнопке показать/скрыть пароль делает поле активным"
    )
    def test_visible_password_by_click_on_visible_button(self, driver):
        driver.get(Urls.FORGOT_PASSWORD_URL)
        page = ResetPasswordPage(driver)
        page.enter_email(generate_email())
        page.click_on_reset_button()
        page.click_on_show_hide_password_button()
        assert page.is_password_field_active()
