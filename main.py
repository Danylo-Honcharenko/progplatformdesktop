# main.py
import flet as ft
import login
from parts.window import apply_theme


def main(page: ft.Page):
    apply_theme(page)
    # Маленькое окно для входа и регистрации, после входа оно увеличивается
    page.window.width = 400
    page.window.height = 500
    page.window.center()
    login.login_page(page)

# Запуск приложения
ft.app(target=main)
