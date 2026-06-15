"""Page Object страницы созданного рецепта (/recipes/<id>)."""

from page_objects.base_page import BasePage
from page_objects.locators.recipe_locators import RecipeLocators as L


class RecipePage(BasePage):
    """Страница отдельного рецепта (открывается после создания)."""

    def is_title_visible(self, name):
        """Проверить, что заголовок рецепта с заданным названием отображается."""
        return self.is_visible(L.title_by_text(name))

    def get_title(self, name):
        """Вернуть текст заголовка рецепта по названию."""
        return self.get_text(L.title_by_text(name))
