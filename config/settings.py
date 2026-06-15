"""Настройки проекта: базовые URL и таймауты.
это нужно для запуска в Docker/CI, где Selenoid доступен по другому адресу.
"""

import os

# Базовый URL  «Продуктового помощника».
BASE_URL = os.getenv(
    "BASE_URL",
    "https://foodgram-frontend-1.foodgram.education-services.ru/",
)

# Относительные пути страниц (на сайте используются /signin и /signup).
SIGNUP_PATH = "signup"
SIGNIN_PATH = "signin"
RECIPES_PATH = "recipes"
CREATE_RECIPE_PATH = "recipes/create"

# Полные URL страниц.
SIGNUP_URL = f"{BASE_URL}{SIGNUP_PATH}"
SIGNIN_URL = f"{BASE_URL}{SIGNIN_PATH}"
RECIPES_URL = f"{BASE_URL}{RECIPES_PATH}"
CREATE_RECIPE_URL = f"{BASE_URL}{CREATE_RECIPE_PATH}"

# Адрес Selenoid. Локально — localhost, в compose — http://selenoid:4444/wd/hub.
SELENOID_URI = os.getenv("SELENOID_URI", "http://localhost:4444/wd/hub")

# Время ожидания элементов (секунды).
TIMEOUT = 10
