"""Вспомогательные функции работы с путями.

Путь до файла формируется через pathlib относительно корня проекта,
чтобы загрузка файла работала независимо от того, откуда запущены тесты.
"""

from pathlib import Path

# Корень проекта — на уровень выше пакета utils.
APP_DIR = Path(__file__).parent.parent


def get_file_path(filename):
    """Вернуть абсолютный путь до файла в директории assets.

    Args:
        filename: имя файла внутри assets (например, "recipe_image.png").

    Returns:
        str: абсолютный путь — именно строку требует send_keys() Selenium.
    """
    return str((APP_DIR / "assets" / filename).resolve())
