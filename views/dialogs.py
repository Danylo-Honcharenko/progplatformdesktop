import flet as ft


def show_message(page: ft.Page, title: str, text: str):
    page.show_dialog(ft.AlertDialog(
        title=ft.Text(title),
        content=ft.Text(text),
    ))
