import flet as ft

from parts.button import Button
from parts.progress_bar import ProgressBar


class QuestView:
    def __init__(self, page: ft.Page):
        self.page = page
        self.presenter = None  # назначается снаружи

    def build(self, chapters, progress):
        self.page.title = "Квест"
        self.page.vertical_alignment = ft.MainAxisAlignment.START

        chapters_row = ft.Row(
            controls=[self._chapter(c) for c in chapters],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=25,
        )

        to_lobby_button = Button('На главную', on_click=lambda e: self.presenter.on_lobby())

        footer = ft.Container(
            ft.Row(
                [
                    ft.Container(
                        ft.Column(
                            [
                                ft.Text('Profile Block', color=ft.Colors.BLACK, size=20),
                                to_lobby_button,
                            ]
                        ),
                        width=150,
                        height=100,
                        bgcolor=ft.Colors.WHITE70,
                    ),
                    ft.Container(
                        ft.Row(self._progress_blocks(progress), spacing=20),
                        bgcolor=ft.Colors.TRANSPARENT,
                        margin=ft.margin.only(left=20)
                    ),
                ],
                spacing=20
            ),
            margin=ft.margin.all(20),
            bgcolor='#d4faf6',
            padding=20,
            border=ft.border.all(1, 'Black'),
            border_radius=10,
        )

        self.page.add(ft.Column(
            controls=[
                chapters_row,
                ft.Divider(height=24, color=ft.Colors.BLACK),
                footer
            ]
        ))

    def _chapter(self, chapter):
        controls = [
            ft.Text(chapter.title, size=24, weight=ft.FontWeight.BOLD),
            ft.Divider(color='black', height=24),
            ft.Container(expand=True),
            ft.Text(chapter.description, size=18, text_align=ft.alignment.center),
            ft.Container(expand=True),
        ]
        if not chapter.enabled:
            controls.append(ft.Text("Недоступно, требуется завершить прошлый модуль", size=14))
        controls.append(Button("Перейти", text_size=24, padding=20, disabled=not chapter.enabled,
                               on_click=lambda e, n=chapter.number: self.presenter.on_open_module(n)))
        return ft.Container(
            content=ft.Column(controls, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=20,
            margin=ft.margin.only(top=25, left=5 if chapter.enabled else 10),
            bgcolor='#d4faf6',
            border=ft.border.all(1, 'Black'),
            border_radius=10,
            width=350,
            height=500,
        )

    def _progress_blocks(self, progress):
        spacer = lambda: ft.Container(ft.Text(' '), margin=ft.margin.symmetric(0, 20),
                                      bgcolor=ft.Colors.TRANSPARENT, width=50)
        blocks = []
        for i, result in enumerate(progress):
            if i:
                blocks.append(spacer())
            blocks.append(ft.Column([ft.Text(f'Progress {i + 1} Block'), self._progress_bar(result)]))
        return blocks

    def _progress_bar(self, result):
        return ft.Container(
            ft.Row(
                controls=[
                    ProgressBar(result[0], 50, 0).create_part(),
                    ProgressBar(result[1], 0, 0).create_part(),
                    ProgressBar(result[2], 0, 0).create_part(),
                    ProgressBar(result[3], 0, 50).create_part(),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=2
            ),
            bgcolor=ft.Colors.TRANSPARENT,
        )
