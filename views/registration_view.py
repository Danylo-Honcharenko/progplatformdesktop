import flet as ft

from components.button import Button
from views.dialogs import show_message


class RegistrationView:
    def __init__(self, page: ft.Page):
        self.page = page
        self.presenter = None  # назначается снаружи

    def show_message(self, title: str, text: str):
        show_message(self.page, title, text)

    def build(self):
        self.page.title = "Регистрация"

        name_field = ft.TextField(label="Имя", width=250, bgcolor=ft.Colors.WHITE)
        password_field = ft.TextField(label="Пароль", password=True, width=250, bgcolor=ft.Colors.WHITE)
        confirm_field = ft.TextField(label="Подтверждение пароля", password=True, width=250,
                                     bgcolor=ft.Colors.WHITE)

        register_button = Button(
            "Зарегистрироваться", width=250, height=48,
            on_click=lambda e: self.presenter.on_register(
                name_field.value, password_field.value, confirm_field.value))
        login_button = Button(
            "Войти", width=250, height=48,
            on_click=lambda e: self.presenter.on_login())

        form = ft.Column(
            [
                ft.Text("Регистрация", size=28, weight=ft.FontWeight.BOLD),
                name_field,
                password_field,
                confirm_field,
                register_button,
                login_button,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
        self.page.add(ft.Container(content=form, alignment=ft.Alignment.CENTER,
                                   padding=ft.Padding(top=20, left=0, right=0, bottom=0)))
