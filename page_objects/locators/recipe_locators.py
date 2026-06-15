"""Локаторы страницы созданного рецепта (/recipes/<id>).

После создания рецепта сайт открывает его страницу, где название выводится
заголовком h1. Проверку названия делаем именно здесь.
"""

from selenium.webdriver.common.by import By


class RecipeLocators:
    """Локаторы элементов страницы рецепта."""

    PAGE_TITLE = (By.TAG_NAME, "h1")

    @staticmethod
    def title_by_text(name):
        """Локатор заголовка рецепта по точному названию.

        Args:
            name: название рецепта.
        """
        return (By.XPATH, f"//h1[normalize-space(text())='{name}']")
