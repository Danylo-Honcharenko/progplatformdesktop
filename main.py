# main.py
import flet as ft
import login
from parts.window import apply_theme, set_login_window


def main(page: ft.Page):
    apply_theme(page)
    set_login_window(page)
    login.login_page(page)

# Запуск приложения
ft.app(target=main)
