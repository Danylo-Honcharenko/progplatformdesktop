from dataclasses import dataclass
from typing import Callable

import flet as ft
import questline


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

        self.navigation_bar = ft.NavigationRail(
            destinations=[
                ft.NavigationRailDestination(icon=item.icon, label=item.label)
                for item in self.items
            ],
            selected_index=0,
            bgcolor=ft.Colors.GREY_100,
            indicator_color=ft.Colors.GREY_300,
            on_change=self.navigate,
        )

        nav_container = ft.Container(
            content=self.navigation_bar,
            bgcolor=ft.Colors.GREY_100,
            border_radius=10,
        )

        # Область справа от меню, меняется при выборе пункта
        self.content_area = ft.Column(expand=True)

        self.page.add(ft.Row([nav_container, self.content_area], expand=True))
        self.items[0].action()

    def navigate(self, e):
        self.items[self.navigation_bar.selected_index].action()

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


def start(page: ft.Page, name: str):
    page.clean()
    UserPage(page, name)
