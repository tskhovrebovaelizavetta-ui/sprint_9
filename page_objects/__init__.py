"""Пакет Page Object — страницы приложения."""

from .base_page import BasePage
from .register_page import RegisterPage
from .login_page import LoginPage
from .main_page import MainPage
from .create_recipe_page import CreateRecipePage
from .recipe_page import RecipePage

__all__ = [
    "BasePage",
    "RegisterPage",
    "LoginPage",
    "MainPage",
    "CreateRecipePage",
    "RecipePage",
]
