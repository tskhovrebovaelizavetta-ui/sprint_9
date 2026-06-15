"""Локаторы страницы создания рецепта (/recipes/create).

На форме рецепта у полей нет атрибутов name — поэтому локаторы строятся
по CSS-классам из реальной разметки сайта и по структуре лейблов.

Поле загрузки файла — именно input[type='file'] (styles_fileInput),
а не кнопка «Выбрать файл»; загрузка выполняется через send_keys() по input.
"""

from selenium.webdriver.common.by import By


class CreateRecipeLocators:
    """Локаторы элементов формы создания рецепта."""

    # Название рецепта: первый обычный текстовый input формы.
    # Берём поле внутри блока с лейблом «Название рецепта».
    NAME_INPUT = (
        By.XPATH,
        "//label[.//div[contains(text(),'Название рецепта')]]"
        "//input[contains(@class,'styles_inputField')]",
    )

    # Поле ввода названия ингредиента (автокомплит).
    INGREDIENT_NAME_INPUT = (
        By.CSS_SELECTOR,
        "input.styles_ingredientsInput__1zzql",
    )

    # Контейнер выпадающего списка автокомплита ингредиентов.
    INGREDIENT_AUTOCOMPLETE_CONTAINER = (
        By.CSS_SELECTOR,
        "div.styles_container__3ukwm",
    )

    # Любой пункт выпадающего списка автокомплита.
    INGREDIENT_AUTOCOMPLETE_OPTION = (
        By.CSS_SELECTOR,
        "div.styles_container__3ukwm > div",
    )

    @staticmethod
    def autocomplete_option_by_text(name):
        """Локатор конкретного пункта автокомплита по точному названию.

        Args:
            name: название ингредиента, как оно отображается в списке.
        """
        return (
            By.XPATH,
            f"//div[contains(@class,'styles_container__3ukwm')]"
            f"/div[normalize-space(text())='{name}']",
        )

    # Поле количества ингредиента.
    INGREDIENT_AMOUNT_INPUT = (
        By.CSS_SELECTOR,
        "input.styles_ingredientsAmountValue__2matT",
    )

    # Кнопка «Добавить ингредиент» (это div с текстом, не button[type]).
    ADD_INGREDIENT_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'styles_ingredientAdd')][contains(.,'Добавить ингредиент')]",
    )

    # Время приготовления — input в блоке с лейблом «Время приготовления».
    COOKING_TIME_INPUT = (
        By.XPATH,
        "//div[contains(@class,'styles_ingredientsTimeInput')]"
        "//input[contains(@class,'styles_inputField')]",
    )

    # Описание рецепта — textarea.
    DESCRIPTION_TEXTAREA = (By.CSS_SELECTOR, "textarea")

    # Поле загрузки изображения: input[type='file'].
    IMAGE_FILE_INPUT = (By.CSS_SELECTOR, "input[type='file']")

    # Кнопка «Создать рецепт».
    SUBMIT_BUTTON = (
        By.XPATH,
        "//button[normalize-space(text())='Создать рецепт']",
    )

    PAGE_TITLE = (By.TAG_NAME, "h1")
    FORM = (By.CSS_SELECTOR, "form")
