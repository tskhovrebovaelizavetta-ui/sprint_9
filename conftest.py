"""Фикстуры pytest для UI-тестов.

driver поднимается один раз на сессию через Selenoid (webdriver.Remote).
Чтобы тесты оставались независимыми, после каждого теста чистятся cookies
и localStorage — следующий тест стартует с «чистого» состояния.
"""

import os

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoAlertPresentException

from config import EXISTING_USER
from page_objects import LoginPage, MainPage


@pytest.fixture(scope="session")
def chrome_options():
    """Параметры Chrome для запуска в Selenoid/CI."""
    options = Options()
    # Headless отключён для локальной отладки — видно, что делает браузер.
    # Для CI/Docker раскомментируй строку ниже.
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    # Отключаем менеджер паролей и автозаполнение — иначе браузер
    # подставляет сохранённый логин поверх вводимого тестом.
    options.add_argument("--disable-autofill-keyboard-accessory-view")
    options.add_argument("--disable-save-password-bubble")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "autofill.profile_enabled": False,
            "autofill.credit_card_enabled": False,
        },
    )
    options.add_experimental_option(
        "excludeSwitches", ["enable-automation"]
    )
    return options


@pytest.fixture(scope="session")
def driver(chrome_options):
    """WebDriver: локальный Chrome или удалённый Selenoid.

    Если задана переменная окружения SELENOID_URI — подключаемся к Selenoid
    (Docker/CI). Иначе поднимаем локальный Chrome — для отладки без Docker.
    Локальный драйвер Selenium 4.6+ скачивает сам (Selenium Manager).
    """
    selenoid_uri = os.getenv("SELENOID_URI")
    with allure.step("Запуск WebDriver"):
        if selenoid_uri:
            remote = webdriver.Remote(
                command_executor=selenoid_uri,
                options=chrome_options,
            )
        else:
            remote = webdriver.Chrome(options=chrome_options)
    yield remote
    with allure.step("Завершение WebDriver"):
        remote.quit()


@pytest.fixture(autouse=True)
def clean_state(driver):
    """Очистить состояние браузера до и после каждого теста.

    Гарантирует независимость тестов: ни один тест не наследует
    cookies/сессию от предыдущего. Также закрывает зависший alert,
    чтобы упавший тест не ронял следующие.
    """
    _dismiss_alert(driver)
    yield
    _dismiss_alert(driver)
    try:
        driver.delete_all_cookies()
        driver.execute_script("window.localStorage.clear();")
        driver.execute_script("window.sessionStorage.clear();")
    except Exception:
        # Игнорируем, если страница ещё не загружена и storage недоступен.
        pass


def _dismiss_alert(driver):
    """Закрыть открытый alert, если он есть (например, ошибка входа)."""
    try:
        driver.switch_to.alert.dismiss()
    except NoAlertPresentException:
        pass
    except Exception:
        pass


@pytest.fixture
def authorized_user(driver):
    """Предусловие: авторизованный пользователь на главной странице.

    Используется тестами создания рецепта. Если вход не удался
    (неверные email/пароль), тест падает с понятным сообщением.
    """
    with allure.step("Авторизация существующего пользователя"):
        login_page = LoginPage(driver)
        login_page.open_page()
        login_page.login(EXISTING_USER["username"], EXISTING_USER["password"])
        main_page = MainPage(driver)
        assert main_page.is_logout_visible(), (
            "Не удалось авторизоваться: проверь email и пароль в "
            "config/test_data.py (EXISTING_USER). Поле на сайте — "
            "«Электронная почта», нужен именно email."
        )
    return driver
