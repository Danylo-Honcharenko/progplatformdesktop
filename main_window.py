from dataclasses import dataclass
from typing import Callable

import flet as ft
import login
import questline
from parts.window import LOGIN_HEIGHT, LOGIN_WIDTH


@dataclass
class MenuItem:
    label: str
    icon: str
    action: Callable[[], None]  # что делать при выборе пункта


class UserPage:
    def __init__(self, page: ft.Page, name: str):
        self.page = page
        self.name = name
        # Единственное место, где описаны пункты меню
        self.items = [
            MenuItem('Профиль', ft.icons.PERSON, self.show_profile),
            MenuItem('Достижения', ft.icons.STAR, self.show_achievements),
            MenuItem('Магазин', ft.icons.SHOP, self.show_shop),
            MenuItem('Прохождение', ft.icons.MAP_ROUNDED, self.open_quest),
        ]
        self.setup_page()

    def setup_page(self):
        self.page.title = "PyLearn"

        self.selected_index = 0
        # NavigationRail подсвечивает только иконку, поэтому пункты меню свои
        self.menu_buttons = [
            self.create_menu_button(item, lambda e, i=index: self.select(i))
            for index, item in enumerate(self.items)
        ]
        # Выход выглядит как пункт меню, но стоит отдельно внизу и не выбирается
        logout_button = self.create_menu_button(
            MenuItem('Выйти', ft.icons.LOGOUT, self.logout),
            lambda e: self.logout(),
        )

        nav_container = ft.Container(
            content=ft.Column(
                [
                    *self.menu_buttons,
                    ft.Container(expand=True),  # прижимает кнопку выхода к низу
                    logout_button,
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            width=110,
            padding=ft.padding.symmetric(vertical=10),
            bgcolor=ft.Colors.GREY_100,
            border_radius=10,
        )

        # Область справа от меню, меняется при выборе пункта
        self.content_area = ft.Column(expand=True)

        self.page.add(ft.Row([nav_container, self.content_area], expand=True))
        self.select(0)

    def create_menu_button(self, item: MenuItem, on_click):
        return ft.Container(
            content=ft.Column(
                [
                    ft.Icon(item.icon, color=ft.Colors.BLACK),
                    ft.Text(item.label, size=12, weight=ft.FontWeight.W_500),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=4,
            ),
            width=100,
            padding=ft.padding.symmetric(vertical=8),
            border_radius=10,
            on_click=on_click,
            on_hover=self.hover,
        )

    def select(self, index: int):
        self.selected_index = index
        for i, button in enumerate(self.menu_buttons):
            button.bgcolor = ft.Colors.GREY_300 if i == index else None
        self.items[index].action()

    def hover(self, e):
        # Выбранный пункт при наведении не меняет цвет
        if e.control is self.menu_buttons[self.selected_index]:
            return
        e.control.bgcolor = ft.Colors.GREY_200 if e.data == "true" else None
        e.control.update()

    def show_content(self, title: str):
        self.content_area.controls = [ft.Text(title, size=24)]
        self.page.update()

    def show_profile(self):
        self.show_content(f"Профиль пользователя: {self.name}")

    def show_achievements(self):
        self.show_content(f"Ачивки пользователя: {self.name}")

    def show_shop(self):
        self.show_content(f"Магазин пользователя: {self.name}")

    def open_quest(self):
        # Отдельный экран без меню. Обращаемся к questline только здесь:
        # модули импортируют друг друга по кругу
        questline.quest(self.page, self.name)

    def logout(self):
        self.page.clean()
        self.page.window.width = LOGIN_WIDTH
        self.page.window.height = LOGIN_HEIGHT
        self.page.window.center()
        login.login_page(self.page)


def start(page: ft.Page, name: str):
    page.clean()
    UserPage(page, name)
