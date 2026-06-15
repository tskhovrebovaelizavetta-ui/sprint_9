"""Локаторы страницы авторизации (/signin).

По реальной разметке форма входа содержит поля email и password
(не username), и одну кнопку «Войти».
"""

from selenium.webdriver.common.by import By


class LoginLocators:
    """Локаторы элементов формы авторизации."""

    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")

    # Кнопка «Войти» — единственная кнопка внутри формы.
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "form button")

    PAGE_TITLE = (By.TAG_NAME, "h1")
    FORM = (By.CSS_SELECTOR, "form")
