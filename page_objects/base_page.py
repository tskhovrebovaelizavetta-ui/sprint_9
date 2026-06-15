"""Базовый класс страниц (Page Object).

Содержит общие методы взаимодействия с элементами через явные ожидания
(WebDriverWait). Локаторов в базовом классе нет — только механика.
"""

from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from config import TIMEOUT


class BasePage:
    """Базовый класс для всех страниц проекта."""

    def __init__(self, driver):
        """Инициализация страницы.

        Args:
            driver: экземпляр WebDriver.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def open(self, url):
        """Открыть указанный URL.

        Args:
            url: полный адрес страницы.
        """
        self.driver.get(url)

    def find(self, locator):
        """Дождаться присутствия элемента в DOM и вернуть его."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible(self, locator):
        """Дождаться видимости элемента и вернуть его."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        """Дождаться кликабельности элемента и кликнуть по нему."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):
        """Очистить поле и ввести текст.

        Очищаем поле комбинацией Ctrl+A + Delete (а не только clear()),
        потому что автозаполнение браузера может вернуть значение обратно
        сразу после обычной очистки.
        """
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(Keys.CONTROL, "a")
        element.send_keys(Keys.DELETE)
        element.send_keys(text)

    def get_text(self, locator):
        """Вернуть текст видимого элемента."""
        return self.find_visible(locator).text

    def is_visible(self, locator):
        """Вернуть True, если элемент стал видимым в пределах таймаута."""
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_present(self, locator):
        """Вернуть True, если элемент присутствует в DOM в пределах таймаута."""
        try:
            self.wait.until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def wait_url_contains(self, part):
        """Дождаться, пока URL будет содержать подстроку."""
        self.wait.until(EC.url_contains(part))

    def current_url(self):
        """Вернуть текущий URL браузера."""
        return self.driver.current_url
