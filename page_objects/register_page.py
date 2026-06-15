"""Page Object страницы регистрации (/signup)."""

from config import SIGNUP_URL
from page_objects.base_page import BasePage
from page_objects.locators.register_locators import RegisterLocators as L


class RegisterPage(BasePage):
    """Страница «Регистрация»."""

    def open_page(self):
        """Открыть страницу регистрации."""
        self.open(SIGNUP_URL)

    def is_form_visible(self):
        """Проверить, что форма регистрации отображается."""
        return self.is_visible(L.FORM)

    def register(self, first_name, last_name, username, email, password):
        """Заполнить все поля формы регистрации и нажать «Создать аккаунт».

        Поля заполняются по порядку: имя, фамилия, имя пользователя,
        email, пароль. Кнопка становится активной после заполнения всех полей.
        """
        self.type_text(L.FIRST_NAME_INPUT, first_name)
        self.type_text(L.LAST_NAME_INPUT, last_name)
        self.type_text(L.USERNAME_INPUT, username)
        self.type_text(L.EMAIL_INPUT, email)
        self.type_text(L.PASSWORD_INPUT, password)
        self.click(L.SUBMIT_BUTTON)
