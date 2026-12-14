import flet as ft

LOGIN_WIDTH = 400
LOGIN_HEIGHT = 500
MAIN_WIDTH = 1200
MAIN_HEIGHT = 800


def apply_theme(page: ft.Page):
    # Фоны светлые, поэтому не берём тёмную тему из системы
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = ft.Colors.WHITE
