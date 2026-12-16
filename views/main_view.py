from dataclasses import dataclass

import flet as ft


@dataclass
class MenuItem:
    key: str  # по ключу презентер понимает, что открыть
    label: str
    icon: str


MENU = [
    MenuItem('profile', 'Профиль', ft.Icons.PERSON),
    MenuItem('courses', 'Курсы', ft.Icons.SCHOOL),
    MenuItem('settings', 'Настройки', ft.Icons.SETTINGS),
]


class MainView:
    def __init__(self, page: ft.Page):
        self.page = page
        self.presenter = None  # назначается снаружи
        self.selected_index = 0

    def build(self):
        self.page.title = "ProgPlatfrom Desktop"

        # NavigationRail подсвечивает только иконку, поэтому пункты меню свои
        self.menu_buttons = [
            self._menu_button(item, lambda e, i=index: self.select(i))
            for index, item in enumerate(MENU)
        ]
        # Выход выглядит как пункт меню, но стоит отдельно внизу и не выбирается
        logout_button = self._menu_button(
            MenuItem('logout', 'Выйти', ft.Icons.LOGOUT),
            lambda e: self.presenter.on_logout(),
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
            padding=ft.Padding.symmetric(vertical=10),
            bgcolor=ft.Colors.GREY_100,
            border_radius=10,
        )

        # Область справа от меню, меняется при выборе пункта
        self.content_area = ft.Column(expand=True)

        self.page.add(ft.Row([nav_container, self.content_area], expand=True))
        self.select(0)

    def _menu_button(self, item: MenuItem, on_click):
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
            padding=ft.Padding.symmetric(vertical=8),
            border_radius=10,
            on_click=on_click,
            on_hover=self._hover,
        )

    def select(self, index: int):
        self.selected_index = index
        for i, button in enumerate(self.menu_buttons):
            button.bgcolor = ft.Colors.GREY_300 if i == index else None
        self.presenter.on_menu(MENU[index].key)

    def _hover(self, e):
        # Выбранный пункт при наведении не меняет цвет
        if e.control is self.menu_buttons[self.selected_index]:
            return
        e.control.bgcolor = ft.Colors.GREY_200 if e.data == "true" else None
        e.control.update()

    def show_content(self, title: str):
        self.content_area.controls = [ft.Text(title, size=24)]
        self.page.update()

    def show_courses(self, titles: list):
        # Небольшие карточки курсов, по нажатию открывается страница курса
        cards = [
            ft.Container(
                content=ft.Text(title, size=22, weight=ft.FontWeight.W_500),
                alignment=ft.Alignment.CENTER,
                width=200,
                height=120,
                bgcolor=ft.Colors.GREY_100,
                border=ft.Border.all(1, ft.Colors.GREY_400),
                border_radius=12,
                ink=True,
                on_click=lambda e, t=title: self.presenter.on_course(t),
            )
            for title in titles
        ]
        self.content_area.controls = [ft.Text("Курсы", size=24), ft.Row(cards, wrap=True)]
        self.page.update()
