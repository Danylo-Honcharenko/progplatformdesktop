import flet as ft

from components.button import Button
from components.progress_bar import create_progress_bar


CARD_COLOR = ft.Colors.GREY_100  # как фон бокового меню
CARD_WIDTH = 350
CARD_SPACING = 25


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
            spacing=CARD_SPACING,
        )

        # Стиль как у пунктов бокового меню: иконка над подписью, серый фон при наведении
        to_lobby_button = ft.Container(
            content=ft.Column(
                [
                    ft.Icon(ft.icons.ARROW_BACK, color=ft.Colors.BLACK),
                    ft.Text('На главную', size=12, weight=ft.FontWeight.W_500),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=4,
            ),
            width=100,
            padding=ft.padding.symmetric(vertical=8),
            border_radius=10,
            on_click=lambda e: self.presenter.on_lobby(),
            on_hover=self._hover_lobby,
        )

        footer = ft.Container(
            ft.Row(
                self._progress_blocks(progress),
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=CARD_SPACING,
            ),
            margin=ft.margin.only(top=10, bottom=20),
            bgcolor=CARD_COLOR,
            padding=ft.padding.symmetric(vertical=20),
            border_radius=10,
            width=CARD_WIDTH * 3 + CARD_SPACING * 2 + 10,
        )

        self.page.add(ft.Column(
            controls=[
                ft.Container(to_lobby_button, margin=ft.margin.only(left=20, top=10)),
                ft.Row(
                    [ft.Container(ft.Text('Курс Python', size=32, weight=ft.FontWeight.BOLD),
                                  width=CARD_WIDTH * 3 + CARD_SPACING * 2, alignment=ft.alignment.center)],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                chapters_row,
                ft.Row([footer], alignment=ft.MainAxisAlignment.CENTER),
            ]
        ))

    def _hover_lobby(self, e):
        e.control.bgcolor = ft.Colors.GREY_200 if e.data == "true" else None
        e.control.update()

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
        controls.append(Button("Перейти", text_size=18, padding=14, width=CARD_WIDTH - 100, disabled=not chapter.enabled,
                               on_click=lambda e, n=chapter.number: self.presenter.on_open_module(n)))
        return ft.Container(
            content=ft.Column(controls, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=20,
            margin=ft.margin.only(top=25),
            bgcolor=CARD_COLOR,
            border_radius=10,
            width=CARD_WIDTH,
            height=500,
        )

    def _progress_blocks(self, progress):
        # Каждый блок той же ширины, что и карточка модуля, и выровнен по её левому краю
        return [
            ft.Container(
                ft.Column([ft.Text('Прогресс'),
                           create_progress_bar(result, width=CARD_WIDTH - 40)]),
                width=CARD_WIDTH,
                padding=ft.padding.only(left=20),
            )
            for i, result in enumerate(progress)
        ]
