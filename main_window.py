import flet as ft
import questline

class UserPage:
    def __init__(self, page: ft.Page, name: str, selected_index: int):
        self.page = page
        self.name = name
        self.selected_index = selected_index
        self.setup_page()

    def setup_page(self):
        self.page.title = "PyLearn"

        self.navigation_bar = ft.NavigationRail(
            destinations=[
                ft.NavigationRailDestination(
                    icon=ft.icons.PERSON,
                    label='Профиль',
                ),
                ft.NavigationRailDestination(
                    icon=ft.icons.STAR,
                    label='Достижения',
                ),
                ft.NavigationRailDestination(
                    icon=ft.icons.SHOP,
                    label='Магазин',
                ),
                ft.NavigationRailDestination(
                    icon=ft.icons.MAP_ROUNDED,
                    label='Прохождение',
                ),
            ],
            selected_index=self.selected_index,
            bgcolor=ft.Colors.GREY_100,
            indicator_color=ft.Colors.GREY_300,
            on_change=self.navigate,
        )

        nav_container = ft.Container(
            content=self.navigation_bar,
            bgcolor=ft.Colors.GREY_100,
            border_radius=10,
        )

        content = ft.Row(
            [
                nav_container,
                self.get_content(),
            ],
            expand=True,
        )
        self.page.add(content)

    def navigate(self, e):
        index = self.navigation_bar.selected_index
        self.page.clean()
        if index == 0:
            UserPage(self.page, self.name, selected_index=0)  # Profile
        elif index == 1:
            UserPage(self.page, self.name, selected_index=1)  # Achievements
        elif index == 2:
            UserPage(self.page, self.name, selected_index=2)  # Shop
        elif index==3:
            self.page.clean()
            questline.quest(self.page,self.name)
        self.page.update()

    def get_content(self):
        # Return the specific content for each page
        if self.selected_index == 0:
            return ft.Column(
                [
                    ft.Text(f"Профиль пользователя: {self.name}", size=24),
                ],
                expand=True,
            )
        elif self.selected_index == 1:
            return ft.Column(
                [
                    ft.Text(f"Ачивки пользователя: {self.name}", size=24),
                ],
                expand=True,
            )
        elif self.selected_index == 2:
            return ft.Column(
                [
                    ft.Text(f"Магазин пользователя: {self.name}", size=24),
                ],
                expand=True,
            )
        else:
            return ft.Column(
                [
                    ft.Text("Прохождение", size=24),
                ],
                expand=True,
            )

def start(page: ft.Page, name: str):
    page.clean()
    UserPage(page, name, selected_index=0)  # Start with the Profile page
