import flet as ft


def show_message(page: ft.Page, title: str, text: str):
    page.dialog = ft.AlertDialog(
        title=ft.Text(title),
        content=ft.Text(text),
        on_dismiss=lambda e: page.update()
    )
    page.dialog.open = True
    page.update()
