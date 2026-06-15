"""Page Object страницы авторизации (/signin)."""

from config import SIGNIN_URL
from page_objects.base_page import BasePage
from page_objects.locators.login_locators import LoginLocators as L


class LoginPage(BasePage):
    """Страница «Войти на сайт»."""

    def open_page(self):
        """Открыть страницу авторизации."""
        self.open(SIGNIN_URL)

    def is_form_visible(self):
        """Проверить, что форма авторизации отображается."""
        return self.is_visible(L.FORM)

    def login(self, username, password):
        """Заполнить форму авторизации и нажать «Войти».

        Поле на сайте подписано «Электронная почта», но вход выполняется
        по логину — в HTML это input с name='email', сюда вводим логин.
        """
        self.type_text(L.EMAIL_INPUT, username)
        self.type_text(L.PASSWORD_INPUT, password)
        self.click(L.SUBMIT_BUTTON)
