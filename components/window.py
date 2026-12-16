import asyncio

import flet as ft

LOGIN_WIDTH = 400
LOGIN_HEIGHT = 500
MAIN_WIDTH = 1200
MAIN_HEIGHT = 920
# Пауза, чтобы окно успело применить предыдущее изменение
_APPLY_DELAY = 0.3


def apply_theme(page: ft.Page):
    # Фоны светлые, поэтому не берём тёмную тему из системы
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = ft.Colors.WHITE


def set_login_window(page: ft.Page):
    # Маленькое окно для входа и регистрации, размер менять нельзя
    _set_window(page, LOGIN_WIDTH, LOGIN_HEIGHT, locked=True)


def set_main_window(page: ft.Page):
    _set_window(page, MAIN_WIDTH, MAIN_HEIGHT, locked=False)


def _set_window(page: ft.Page, width: int, height: int, locked: bool):
    # Окно меняем в цикле событий Flet: из обычного потока обновления окна
    # во Flet 1.x не применяются
    page.run_task(_apply_window, page, width, height, locked)


async def _apply_window(page: ft.Page, width: int, height: int, locked: bool):
    # window.resizable не используем: после resizable=False окно перестаёт
    # менять размер и из кода (проверено и на Flet 1.1.4). Фиксируем размер
    # через мин/макс. Каждый шаг отдельным обновлением с паузой, иначе
    # старые ограничения мешают изменить размер.
    window = page.window

    window.min_width = window.min_height = 0
    window.max_width = window.max_height = 10000
    page.update()
    await asyncio.sleep(_APPLY_DELAY)

    window.width = width
    window.height = height
    window.maximizable = not locked
    page.update()
    await asyncio.sleep(_APPLY_DELAY)

    if locked:
        window.min_width = window.max_width = width
        window.min_height = window.max_height = height
    # center() во Flet 1.x асинхронный
    await window.center()
    page.update()
