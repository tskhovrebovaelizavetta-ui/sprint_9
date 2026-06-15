"""Тесты функциональности «Создание аккаунта»."""

import allure

from config import REGISTRATION_DATA, SIGNIN_PATH
from page_objects import RegisterPage, LoginPage


@allure.feature("Создание аккаунта")
class TestRegistration:
    """Проверки регистрации нового пользователя."""

    @allure.title("Регистрация с заполнением всех полей формы")
    def test_create_account(self, driver):
        """После регистрации происходит переход на страницу авторизации,
        и отображается форма авторизации."""
        register_page = RegisterPage(driver)

        with allure.step("Открыть страницу регистрации"):
            register_page.open_page()

        with allure.step("Заполнить форму и нажать «Создать аккаунт»"):
            register_page.register(
                first_name=REGISTRATION_DATA["first_name"],
                last_name=REGISTRATION_DATA["last_name"],
                username=REGISTRATION_DATA["username"],
                email=REGISTRATION_DATA["email"],
                password=REGISTRATION_DATA["password"],
            )

        with allure.step("Проверить переход на страницу авторизации"):
            register_page.wait_url_contains(SIGNIN_PATH)
            assert SIGNIN_PATH in register_page.current_url(), (
                "Не произошёл переход на страницу авторизации"
            )

        with allure.step("Проверить отображение формы авторизации"):
            login_page = LoginPage(driver)
            assert login_page.is_form_visible(), (
                "Форма авторизации не отображается"
            )
