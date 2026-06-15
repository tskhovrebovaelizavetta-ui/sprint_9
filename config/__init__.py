"""Пакет конфигурации: настройки и тестовые данные."""

from .settings import (
    BASE_URL,
    SIGNUP_URL,
    SIGNIN_URL,
    RECIPES_URL,
    CREATE_RECIPE_URL,
    SIGNUP_PATH,
    SIGNIN_PATH,
    RECIPES_PATH,
    CREATE_RECIPE_PATH,
    SELENOID_URI,
    TIMEOUT,
)
from .test_data import (
    REGISTRATION_DATA,
    LOGIN_DATA,
    EXISTING_USER,
    RECIPE_DATA,
)

__all__ = [
    "BASE_URL",
    "SIGNUP_URL",
    "SIGNIN_URL",
    "RECIPES_URL",
    "CREATE_RECIPE_URL",
    "SIGNUP_PATH",
    "SIGNIN_PATH",
    "RECIPES_PATH",
    "CREATE_RECIPE_PATH",
    "SELENOID_URI",
    "TIMEOUT",
    "REGISTRATION_DATA",
    "LOGIN_DATA",
    "EXISTING_USER",
    "RECIPE_DATA",
]
