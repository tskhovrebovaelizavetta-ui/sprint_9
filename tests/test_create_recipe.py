"""Тесты функциональности «Создание рецепта».

Предусловие — авторизованный пользователь (фикстура authorized_user).
"""

import allure

from config import RECIPE_DATA
from page_objects import MainPage, CreateRecipePage, RecipePage


@allure.feature("Создание рецепта")
class TestCreateRecipe:
    """Проверки создания нового рецепта."""

    @allure.title("Создание рецепта с заполнением всех полей формы")
    def test_create_recipe(self, authorized_user):
        """После создания рецепта открывается его страница
        с названием, которое заполняли при создании."""
        driver = authorized_user
        main_page = MainPage(driver)

        with allure.step("Перейти на страницу «Создать рецепт»"):
            main_page.go_to_create_recipe()

        create_page = CreateRecipePage(driver)

        with allure.step("Проверить отображение формы создания рецепта"):
            assert create_page.is_form_visible(), (
                "Форма создания рецепта не отображается"
            )

        with allure.step("Заполнить форму и создать рецепт"):
            create_page.create_recipe(
                name=RECIPE_DATA["name"],
                ingredient_name=RECIPE_DATA["ingredient_name"],
                ingredient_amount=RECIPE_DATA["ingredient_amount"],
                cooking_time=RECIPE_DATA["cooking_time"],
                description=RECIPE_DATA["description"],
                image_filename=RECIPE_DATA["image_filename"],
            )

        recipe_page = RecipePage(driver)

        with allure.step("Проверить отображение страницы созданного рецепта"):
            assert recipe_page.is_title_visible(RECIPE_DATA["name"]), (
                "Страница созданного рецепта не отображается"
            )

        with allure.step("Проверить название созданного рецепта"):
            assert recipe_page.get_title(RECIPE_DATA["name"]) == RECIPE_DATA["name"], (
                "Название рецепта не совпадает с заданным"
            )
