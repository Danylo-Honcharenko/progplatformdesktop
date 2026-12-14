# main.py
import flet as ft
import login
from parts.window import LOGIN_HEIGHT, LOGIN_WIDTH, apply_theme


def main(page: ft.Page):
    apply_theme(page)
    # Маленькое окно для входа и регистрации, после входа оно увеличивается
    page.window.width = LOGIN_WIDTH
    page.window.height = LOGIN_HEIGHT
    page.window.center()
    login.login_page(page)

# Запуск приложения
ft.app(target=main)
