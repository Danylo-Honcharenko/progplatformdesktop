# main.py
import flet as ft
from navigator import Navigator
from components.window import apply_theme, set_login_window


def main(page: ft.Page):
    apply_theme(page)
    set_login_window(page)
    Navigator(page).show_login()

# Запуск приложения
ft.app(target=main)
