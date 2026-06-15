"""Тестовые данные для автотестов.


"""

import os
import time

# Уникальный суффикс на каждый запуск тестов (по метке времени).
_UNIQUE = str(int(time.time()))

# Данные для регистрации нового пользователя.
REGISTRATION_DATA = {
    "first_name": "Elizaveta",
    "last_name": "Testova",
    "username": "user_1",
    "email": "user_1@yandex.ru",
    "password": "123aaa123AAA",
}

# Данные для авторизации тем же пользователем, которого зарегистрировали.
LOGIN_DATA = {
    "email": REGISTRATION_DATA["email"],
    "password": REGISTRATION_DATA["password"],
}

# Существующий пользователь для тестов авторизации и создания рецепта.
# ВНИМАНИЕ: на сайте поле подписано «Электронная почта», но по факту вход
# выполняется по ЛОГИНУ (имени пользователя), а не по email. Поэтому здесь
# хранится именно логин. При тестировании все тесты проходили 14.06.2026 - зеленые
EXISTING_USER = {
    "username": os.getenv("FOODGRAM_USERNAME", "лиз"),
    "password": os.getenv("FOODGRAM_PASSWORD", "AAAaaa123"),
}

# Данные для создания рецепта.
RECIPE_DATA = {
    "name": f"Тестовый рецепт {_UNIQUE}",
    "cooking_time": "5",
    "description": "Описание тестового рецепта для проверки создания.",
    # Ингредиент должен существовать в справочнике сайта, чтобы появиться
    # в выпадающем списке автокомплита при вводе названия.
   
    "ingredient_name": "картофель",
    "ingredient_amount": "200",
    # Имя файла внутри директории assets.
    "image_filename": "recipe_image.png",
}
