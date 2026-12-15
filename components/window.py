import time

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
    # window.resizable не используем: во Flet 0.25.2 после resizable=False
    # окно перестаёт менять размер и из кода. Фиксируем через мин/макс размер.
    window = page.window

    # Сначала отдельным обновлением снимаем старые ограничения, иначе они
    # не дадут изменить размер
    window.min_width = window.min_height = 0
    window.max_width = window.max_height = 10000
    page.update()
    time.sleep(_APPLY_DELAY)

    window.width = width
    window.height = height
    window.maximizable = not locked
    window.center()
    page.update()

    if locked:
        time.sleep(_APPLY_DELAY)
        window.resizable = False
        window.min_width = window.max_width = width
        window.min_height = window.max_height = height
        page.update()
    else:
        window.resizable = True
