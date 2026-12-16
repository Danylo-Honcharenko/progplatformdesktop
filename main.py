# main.py
import flet as ft
from navigator import Navigator
from components.window import apply_theme


async def main(page: ft.Page):
    apply_theme(page)
    page.update()
    # Окно один раз ставим по центру экрана, дальше размер не меняется
    await page.window.center()
    Navigator(page).show_login()

# Запуск приложения
ft.run(main)
