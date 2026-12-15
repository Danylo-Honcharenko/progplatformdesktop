import flet as ft

from components.button import Button
from views.dialogs import show_message


class LoginView:
    def __init__(self, page: ft.Page):
        self.page = page
        self.presenter = None  # назначается снаружи

    def show_message(self, title: str, text: str):
        show_message(self.page, title, text)

    def build(self):
        self.page.title = "Авторизация"

        name_field = ft.TextField(label="Имя", width=250, bgcolor=ft.Colors.WHITE)
        password_field = ft.TextField(label="Пароль", password=True, width=250, bgcolor=ft.Colors.WHITE)

        login_button = Button(
            "Войти", width=250, height=48,
            on_click=lambda e: self.presenter.on_login(name_field.value, password_field.value))
        registration_button = Button(
            "Создать аккаунт", width=250, height=48,
            on_click=lambda e: self.presenter.on_registration())

        form = ft.Column(
            [
                ft.Text("Вход", size=28, weight=ft.FontWeight.BOLD),
                name_field,
                password_field,
                login_button,
                registration_button,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
        self.page.add(ft.Container(content=form, alignment=ft.alignment.center,
                                   padding=ft.Padding(top=20, left=0, right=0, bottom=0)))
