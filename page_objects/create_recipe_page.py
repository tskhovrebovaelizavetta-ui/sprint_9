"""Page Object страницы создания рецепта (/recipes/create)."""

from config import CREATE_RECIPE_URL
from page_objects.base_page import BasePage
from page_objects.locators.create_recipe_locators import CreateRecipeLocators as L
from utils import get_file_path


class CreateRecipePage(BasePage):
    """Страница «Создание рецепта»."""

    def open_page(self):
        """Открыть страницу создания рецепта."""
        self.open(CREATE_RECIPE_URL)

    def is_form_visible(self):
        """Проверить, что форма создания рецепта отображается."""
        return self.is_visible(L.FORM)

    def set_name(self, name):
        """Заполнить название рецепта."""
        self.type_text(L.NAME_INPUT, name)

    def add_ingredient(self, name, amount):
        """Добавить ингредиент из выпадающего списка.

        Вводим название — появляется автокомплит, выбираем пункт с точным
        совпадением по тексту, указываем количество и жмём «Добавить ингредиент».
        """
        self.type_text(L.INGREDIENT_NAME_INPUT, name)
        # Выбор пункта автокомплита с совпадающим названием.
        self.click(L.autocomplete_option_by_text(name))
        self.type_text(L.INGREDIENT_AMOUNT_INPUT, amount)
        self.click(L.ADD_INGREDIENT_BUTTON)

    def set_cooking_time(self, minutes):
        """Заполнить время приготовления."""
        self.type_text(L.COOKING_TIME_INPUT, minutes)

    def set_description(self, text):
        """Заполнить описание рецепта."""
        self.type_text(L.DESCRIPTION_TEXTAREA, text)

    def upload_image(self, filename):
        """Загрузить изображение через input[type='file'].

        Загрузка выполняется методом send_keys() по input-элементу
        (не через кнопку «Выбрать файл»). Путь формируется через pathlib.
        """
        file_input = self.find(L.IMAGE_FILE_INPUT)
        file_input.send_keys(get_file_path(filename))

    def submit(self):
        """Нажать кнопку «Создать рецепт»."""
        self.click(L.SUBMIT_BUTTON)

    def create_recipe(self, name, ingredient_name, ingredient_amount,
                      cooking_time, description, image_filename):
        """Полный сценарий создания рецепта со всеми полями."""
        self.set_name(name)
        self.add_ingredient(ingredient_name, ingredient_amount)
        self.set_cooking_time(cooking_time)
        self.set_description(description)
        self.upload_image(image_filename)
        self.submit()
