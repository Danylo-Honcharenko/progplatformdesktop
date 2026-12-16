import flet as ft

# Одно окно фиксированного размера на всё приложение, без смены размеров
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 920


def apply_theme(page: ft.Page):
    # Фоны светлые, поэтому не берём тёмную тему из системы
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = ft.Colors.WHITE
    page.window.width = WINDOW_WIDTH
    page.window.height = WINDOW_HEIGHT
    page.window.min_width = 800
    page.window.min_height = 600
