"""Локаторы главной страницы (список рецептов).

На главной после входа появляется пункт меню «Выход» (ссылка без href,
отличается текстом) и навигация со ссылкой «Создать рецепт».
Карточки рецептов содержат ссылку-заголовок с названием рецепта.
"""

from selenium.webdriver.common.by import By


class MainLocators:
    """Локаторы элементов главной страницы и карточек рецептов."""

    # Пункт меню «Выход» — ссылка без href, ищем по тексту.
    LOGOUT_LINK = (By.XPATH, "//a[normalize-space(text())='Выход']")

    # Навигационная ссылка «Создать рецепт».
    CREATE_RECIPE_NAV = (By.CSS_SELECTOR, "a[href='/recipes/create']")

    PAGE_TITLE = (By.TAG_NAME, "h1")

    # Ссылка-заголовок карточки рецепта.
    RECIPE_CARD_TITLE = (By.CSS_SELECTOR, "a.style_card__title__1iaT0")

    @staticmethod
    def recipe_card_by_name(name):
        """Локатор карточки рецепта по точному названию.

        Args:
            name: название рецепта, отображаемое в карточке.

        Returns:
            tuple: локатор (By.XPATH, ...) ссылки-заголовка с этим названием.
        """
        return (
            By.XPATH,
            f"//a[contains(@class,'style_card__title__1iaT0')]"
            f"[normalize-space(text())='{name}']",
        )
