"""Page Object главной страницы (список рецептов)."""

from config import RECIPES_URL
from page_objects.base_page import BasePage
from page_objects.locators.main_locators import MainLocators as L


class MainPage(BasePage):
    """Главная страница со списком рецептов."""

    def open_page(self):
        """Открыть главную страницу."""
        self.open(RECIPES_URL)

    def is_logout_visible(self):
        """Проверить наличие пункта «Выход» (признак авторизации)."""
        return self.is_visible(L.LOGOUT_LINK)

    def go_to_create_recipe(self):
        """Перейти на страницу создания рецепта по навигации."""
        self.click(L.CREATE_RECIPE_NAV)

    def is_recipe_card_visible(self, name):
        """Проверить, что карточка рецепта с заданным названием видна."""
        return self.is_visible(L.recipe_card_by_name(name))

    def get_recipe_card_text(self, name):
        """Вернуть текст заголовка карточки рецепта по названию."""
        return self.get_text(L.recipe_card_by_name(name))
