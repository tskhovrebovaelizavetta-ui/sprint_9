"""Пакет локаторов для Page Object."""

from .register_locators import RegisterLocators
from .login_locators import LoginLocators
from .main_locators import MainLocators
from .create_recipe_locators import CreateRecipeLocators
from .recipe_locators import RecipeLocators

__all__ = [
    "RegisterLocators",
    "LoginLocators",
    "MainLocators",
    "CreateRecipeLocators",
    "RecipeLocators",
]
