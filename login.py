import sqlite3

import flet as ft

import main_window
import registration
from parts.button import Button
from parts.window import MAIN_HEIGHT, MAIN_WIDTH


def login_page(page: ft.Page):
    page.title = "Авторизация"

    name_field = ft.TextField(label="Имя", width=250,bgcolor=ft.Colors.WHITE)
    password_field = ft.TextField(label="Пароль", password=True, width=250,bgcolor=ft.Colors.WHITE)


    def open_main_window(name):
        page.clean()
        page.window.width = MAIN_WIDTH
        page.window.height = MAIN_HEIGHT
        page.window.center()
        main_window.start(page, name)


    def go_to_registration(e):
        page.clean()
        registration.registration_page(page)


    def on_login_click(e):
        db_user = sqlite3.connect('base.users')
        cur = db_user.cursor()
        registration.create_users_table(cur)
        cur.execute('SELECT * FROM users WHERE nickname = ? AND password = ?',(name_field.value,password_field.value))
        row = cur.fetchone()
        if row is not None:
            name = row[1]
            password = row[2]
            if name_field.value == name and password_field.value == password:
                db_user.close()
                open_main_window(name)
                return
            else:
                page.dialog = ft.AlertDialog(
                    title=ft.Text("Ошибка"),
                    content=ft.Text("Неверные имя или пароль!"),
                    on_dismiss=lambda e: page.update()
                )
                page.dialog.open = True
        else:
            page.dialog = ft.AlertDialog(
                title=ft.Text("Ошибка"),
                content=ft.Text("Неверные имя или пароль!"),
                on_dismiss=lambda e: page.update()
            )
            page.dialog.open = True
        db_user.close()
        page.update()


    login_button = Button("Войти", on_click=on_login_click, width=250, height=48)
    registration_button = Button("Создать аккаунт", on_click=go_to_registration, width=250, height=48)
    login_form = ft.Column(
        [
            name_field,
            password_field,
            login_button,
            registration_button
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )


    page.add(ft.Container(content=login_form, alignment=ft.alignment.center, padding=ft.Padding(top=20,left=0,right=0,bottom=0)))
