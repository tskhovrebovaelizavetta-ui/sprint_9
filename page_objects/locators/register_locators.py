"""Локаторы страницы регистрации (/signup).

Форма содержит 5 полей: имя, фамилия, имя пользователя, email, пароль —
все различаются по атрибуту name. Кнопка «Создать аккаунт» активна
только когда заполнены все поля.
"""

from selenium.webdriver.common.by import By


class RegisterLocators:
    """Локаторы элементов формы регистрации."""

    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[name='first_name']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[name='last_name']")
    USERNAME_INPUT = (By.CSS_SELECTOR, "input[name='username']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")

    # Кнопка «Создать аккаунт».
    SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space(text())='Создать аккаунт']")

    PAGE_TITLE = (By.TAG_NAME, "h1")
    FORM = (By.CSS_SELECTOR, "form")
