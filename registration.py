# registration.py
import flet as ft
from parts.button import Button
import login
import sqlite3


def create_users_table(cur):
    cur.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        nickname TEXT,
        password TEXT,
        module1_progress TEXT DEFAULT '[1,0,0,0]',
        module2_progress TEXT DEFAULT '[1,0,0,0]',
        module3_progress TEXT DEFAULT '[1,0,0,0]',
        frames TEXT DEFAULT '[1,0,0]',
        background TEXT DEFAULT '[1,0,0]'
    )""")


def registration_page(page: ft.Page):
    page.title = "Регистрация"

    name_field = ft.TextField(label="Имя", width=250,bgcolor=ft.Colors.WHITE)
    password_field = ft.TextField(label="Пароль", password=True, width=250,bgcolor=ft.Colors.WHITE)
    confirm_password_field = ft.TextField(label="Подтверждение пароля", password=True, width=250,bgcolor=ft.Colors.WHITE)


    def on_register_click(e):
        db_user = sqlite3.connect('base.users')
        cur = db_user.cursor()
        create_users_table(cur)


        if password_field.value != confirm_password_field.value:
            page.dialog = ft.AlertDialog(
                title=ft.Text("Ошибка"),
                content=ft.Text("Пароли не совпадают!"),
                on_dismiss=lambda e: page.update()
            )
            page.dialog.open = True
        elif not name_field.value or not password_field.value:
            page.dialog = ft.AlertDialog(
                title=ft.Text("Ошибка"),
                content=ft.Text("Заполните все поля!"),
                on_dismiss=lambda e: page.update()
            )
            page.dialog.open = True
        else:
            cur.execute('INSERT INTO users (nickname, password) VALUES(?, ?)',(name_field.value,password_field.value))
            page.dialog = ft.AlertDialog(
                title=ft.Text("Успех"),
                content=ft.Text(f"Регистрация успешна! Добро пожаловать, {name_field.value}!"),
                on_dismiss=lambda e: page.update()
            )
            page.dialog.open = True
        db_user.commit()
        db_user.close()
        page.update()


    def go_to_login(e):
        page.clean()
        login.login_page(page)


    register_button = Button("Зарегистрироваться", on_click=on_register_click, width=250, height=48)
    login_text = Button("Войти", on_click=go_to_login, width=250, height=48)


    registration_form = ft.Column(
        [
            ft.Text("Регистрация", size=28, weight=ft.FontWeight.BOLD),
            name_field,
            password_field,
            confirm_password_field,
            register_button,
            login_text
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )


    page.add(ft.Container(content=registration_form, alignment=ft.alignment.center,
                          padding=ft.Padding(top=20, left=0, right=0, bottom=0)))
