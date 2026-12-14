import flet as ft
from parts.button import Button
import main_window
from Module_1.Module_1_Info import *


class Chapter:
    def __init__(self, title: str, description: str, button_enabled: bool, number: int, name: str, page: ft.Page):
        self.title = title
        self.description = description
        self.button_enabled = button_enabled
        self.number = number
        self.name = name
        self.page = page

    def create_container(self):
        if (self.button_enabled == True):
            return ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text(self.title, size=24, text_align=ft.alignment.top_center, weight=ft.FontWeight.BOLD),
                        ft.Divider(color='black', height=24),
                        ft.Container(expand=True),  # Заголовок
                        ft.Text(self.description, size=18, text_align=ft.alignment.center),
                        ft.Container(expand=True),  # Описание
                        Button("Перейти", on_click=lambda e: module_1_info(self.page, self.name), text_size=24, padding=20),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    # spacing=50,  # Расстояние между элементами
                ),
                padding=20,
                margin=ft.margin.only(top=25, left=5),
                bgcolor='#d4faf6',
                border=ft.border.all(1, 'Black'),
                border_radius=10,
                width=350,
                height=500,
            )
        else:
            return ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text(self.title, size=24, weight=ft.FontWeight.BOLD),
                        ft.Divider(color='black', height=24),
                        ft.Container(expand=True),  # Заголовок
                        ft.Text(self.description, size=18, text_align=ft.alignment.center),
                        ft.Container(expand=True),
                        ft.Text("Недоступно, требуется завершить прошлый модуль", size=14),
                        Button("Перейти", on_click=lambda e: print(f"Переход к {self.title}"), text_size=24, padding=20, disabled=True),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=20,
                margin=ft.margin.only(top=25, left=10),
                bgcolor='#d4faf6',
                border=ft.border.all(1, 'Black'),
                border_radius=10,
                width=350,
                height=500,
            )


def quest(page: ft.Page, name: str):
    page.clean()
    page.title = "Квест"
    page.vertical_alignment = ft.MainAxisAlignment.START

    # Создаем главы квеста
    chapter1 = Chapter("Модуль 1: Введение в основы программирования",
                       "     Здесь мы познакомимся с базовыми концепциями программирования и терминологией, создадим простейшие программы с использованием переменных и типов данных",
                       button_enabled=True, number=1, name=name, page=page).create_container()
    chapter2 = Chapter("Модуль 2: Управляющие конструкции",
                       "    Здесь мы научимся использоваться условия и циклы для управления потоком выполнения программы",
                       button_enabled=False, number=2, name=name, page=page).create_container()
    chapter3 = Chapter("Модуль 3: Функции и базовая работа с данными",
                       "    Здесь мы обучимся структуре и использованию функций для упрощения кода, работе с коллекциями данных",
                       button_enabled=False, number=3, name=name, page=page).create_container()

    # Создаем ряд с главами
    chapters_row = ft.Row(
        controls=[chapter1, chapter2, chapter3],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=25,
    )

    to_lobby_button = Button('На главную', on_click=lambda e: main_window.start(page, name))

    def progress_checker(column):
        db_user = sqlite3.connect('base.users')
        cur = db_user.cursor()
        cur.execute(f'SELECT {column} FROM users WHERE nickname = ?', (name,))
        result = ast.literal_eval(cur.fetchone()[0])
        db_user.commit()
        db_user.close()
        return ft.Container(
            ft.Row(
                controls=[
                    ProgressBar(result[0], 50, 0).create_part(),
                    ProgressBar(result[1], 0, 0).create_part(),
                    ProgressBar(result[2], 0, 0).create_part(),
                    ProgressBar(result[3], 0, 50).create_part(),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=2  # Пробел между контейнерами
            ),
            bgcolor=ft.Colors.TRANSPARENT,
        )


    footer = ft.Container(
        ft.Row(
            [
                ft.Container(
                    ft.Column(
                        [
                            ft.Text('Profile Block',color=ft.Colors.BLACK,size=20),
                            to_lobby_button,
                        ]
                    ),
                    width=150,
                    height=100,
                    bgcolor=ft.Colors.WHITE70,
                ),
                ft.Container(
                    ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Text('Progress 1 Block'),
                                    progress_checker('module1_progress')
                                ]
                            ),
                            ft.Container(
                                ft.Text(' '),
                                margin=ft.margin.symmetric(0,20),
                                bgcolor=ft.Colors.TRANSPARENT,
                                width=50
                            ),
                            ft.Column(
                                [
                                    ft.Text('Progress 2 Block'),
                                    progress_checker('module2_progress')
                                ]
                            ),
                            ft.Container(
                                ft.Text(' '),
                                margin=ft.margin.symmetric(0, 20),
                                bgcolor=ft.Colors.TRANSPARENT,
                                width=50
                            ),
                            ft.Column(
                                [
                                    ft.Text('Progress 3 Block'),
                                    progress_checker('module3_progress')
                                ],
                                #column
                            ),
                        ],
                        spacing=20,
                        # row
                    ),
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

    quest_content = ft.Column(
        controls=[
            chapters_row,
            ft.Divider(height=24, color=ft.Colors.BLACK),
            footer
        ]
    )

    page.add(quest_content)
