import flet as ft
from parts.button import Button
import romanify
import sqlite3
import ast
from parts.progress_bar import ProgressBar
from parts.test_manager import TestManager


class TaskPage:
    def __init__(self, page: ft.Page, name: str, selected_index: int):
        self.page = page
        self.name = name
        self.selected_index = selected_index
        self.setup_page()

    def setup_page(self):
        self.page.clean()


        self.page.title = "PyLearn"

        def progress_checker():
            db_user = sqlite3.connect('base.users')
            cur = db_user.cursor()
            cur.execute('SELECT module1_progress FROM users WHERE nickname = ?', (self.name,))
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
                margin=ft.margin.only(left=370)
            )

        task_text = ft.Column(
            controls=[
                ft.Text("Задание", size=24, weight=ft.FontWeight.BOLD),
                ft.Text("Напишите программу, которая выводит 'Hello, World!' на экран.")
            ],
            alignment=ft.MainAxisAlignment.START,
            spacing=10,
            width=self.page.window.width * 0.4,
            height=550,
        )

        def test_container():
            row1 = ft.Row(alignment=ft.MainAxisAlignment.SPACE_EVENLY)
            row2 = ft.Row(alignment=ft.MainAxisAlignment.SPACE_EVENLY)
            used_id = []
            test_text = []
            for i in range(6):
                temp = TestManager(database="parts/tests.module1", used_id=used_id).get_task()
                used_id.append(temp[1])
                test_text.append(temp[0])
            cur_item = 1
            for item in test_text:
                task_container = ft.Container(
                    ft.Column(
                        [
                            ft.Text(f'{item[1]}'),
                            ft.RadioGroup(
                                ft.Column(
                                    [
                                        ft.Radio(label=f'{item[2]}', value=f'{item[2]}'.lower()),
                                        ft.Radio(label=f'{item[3]}', value=f'{item[3]}'.lower()),
                                        ft.Radio(label=f'{item[4]}', value=f'{item[4]}'.lower()),
                                    ],
                                ),
                            ),
                            Button('Confirm')
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    padding=20,
                    bgcolor=ft.Colors.AMBER_50,
                    border=ft.border.all(1, ft.Colors.AMBER_200),
                    border_radius=10,
                    width=350,
                    height=250
                )
                if cur_item < 4:
                    row1.controls.append(task_container)
                else:
                    row2.controls.append(task_container)
                cur_item += 1
            return ft.Column(
                [
                    row1,
                    row2
                ]
            )

        input_field = ft.Column(
            controls=[
                ft.Text("Ваше решение", size=24, weight=ft.FontWeight.BOLD),
                ft.TextField(
                    multiline=True,
                    hint_text="Введите ваше решение здесь...",
                    width=400,

                )
            ],
            alignment=ft.MainAxisAlignment.START,
            spacing=10,
            width=self.page.window.width * 0.4,
            height=550
        )

        # Создаем ряд с двумя контейнерами
        row = ft.Row(
            controls=[
                ft.Container(content=task_text, padding=20, bgcolor=ft.Colors.WHITE, border_radius=10),
                ft.Container(content=input_field, padding=20, bgcolor=ft.Colors.WHITE, border_radius=10)
            ],
            alignment=ft.MainAxisAlignment.SPACE_EVENLY,
            spacing=20
        )

        footer = ft.Container(
            ft.Row(
                [
                    ft.Container(
                        content=Button('10', on_click=lambda e: print('1'), text_size=24, padding=0, width=50, height=50),
                        margin=ft.margin.only(left=10),
                        width=50,
                        height=50,
                        bgcolor=ft.Colors.TRANSPARENT
                    ),
                    progress_checker(),
                    ft.Container(
                        content=Button('10', on_click=lambda e: print('1'), text_size=24, padding=0, width=50, height=50),
                        width=50,
                        height=50,
                        bgcolor=ft.Colors.TRANSPARENT,
                        margin=ft.margin.only(left=300),
                    ),
                    ft.Container(
                        content=Button('10', on_click=lambda e: print('1'), text_size=24, padding=0, width=50, height=50),
                        width=50,
                        height=50,
                        bgcolor=ft.Colors.TRANSPARENT,
                        margin=ft.margin.only(left=10),
                    )
                ],
            ),
            bgcolor=ft.Colors.WHITE,
            height=100,
            padding=20,
            margin=ft.margin.only(top=20,left=20,right=20),
            border_radius=10
        )

        full_page = ft.Column(
            controls=[
                ft.Container(content=test_container(), expand=True, bgcolor=ft.Colors.WHITE, height=550, padding=20, margin=ft.margin.all(10),
                             border_radius=10),
                ft.Divider(height=24, color=ft.Colors.BLACK),
                footer
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10,
        )

        # Добавляем ряд на страницу
        self.page.add(full_page)
