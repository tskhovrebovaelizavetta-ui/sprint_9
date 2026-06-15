"""Тесты функциональности «Авторизация»."""

import allure

from config import EXISTING_USER, RECIPES_PATH
from page_objects import LoginPage, MainPage


@allure.feature("Авторизация")
class TestLogin:
    """Проверки авторизации пользователя."""

    @allure.title("Авторизация с заполнением всех полей формы")
    def test_login(self, driver):
        """После авторизации происходит переход на главную страницу,
        и отображается кнопка «Выход»."""
        login_page = LoginPage(driver)

        with allure.step("Открыть страницу авторизации"):
            login_page.open_page()

        with allure.step("Проверить отображение формы авторизации"):
            assert login_page.is_form_visible(), (
                "Форма авторизации не отображается"
            )

        with allure.step("Заполнить форму и нажать «Войти»"):
            login_page.login(
                username=EXISTING_USER["username"],
                password=EXISTING_USER["password"],
            )

        with allure.step("Проверить переход на главную страницу"):
            login_page.wait_url_contains(RECIPES_PATH)
            assert RECIPES_PATH in login_page.current_url(), (
                "Не произошёл переход на главную страницу"
            )

        with allure.step("Проверить отображение кнопки «Выход»"):
            main_page = MainPage(driver)
            assert main_page.is_logout_visible(), (
                "Кнопка «Выход» не отображается"
            )
