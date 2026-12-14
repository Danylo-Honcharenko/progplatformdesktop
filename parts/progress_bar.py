import flet as ft

class ProgressBar:
    def __init__(self, style: int, left_side: int, right_side: int):
        self.style = style  # 1 - yellow, #0 - white, #2 - green
        self.left_side = left_side
        self.right_side = right_side

    def create_part(self):
        colors = [ft.Colors.GREY, ft.Colors.YELLOW, ft.colors.GREEN]
        return ft.Container(
            content=ft.Text(" ", size=20),
            bgcolor=colors[self.style],
            border_radius=ft.border_radius.horizontal(left=self.left_side, right=self.right_side),  # Полукруглый край слева
            width=50,
            height=50,
            border=ft.border.all(1, ft.Colors.BLACK),
        )