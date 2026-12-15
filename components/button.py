import flet as ft


class Button(ft.ElevatedButton):
    """Кнопка с единым стилем приложения.

    text_size и padding задают размер, остальные параметры
    (width, height, disabled и т.д.) передаются в ft.ElevatedButton.
    """

    def __init__(self, text: str, on_click=None, text_size: int = 16, padding: int = 10, **kwargs):
        super().__init__(
            text=text,
            on_click=on_click,
            style=ft.ButtonStyle(
                # DISABLED должен стоять первым, иначе его перекроет DEFAULT
                color={
                    ft.ControlState.DISABLED: ft.Colors.WHITE,
                    ft.ControlState.DEFAULT: ft.Colors.WHITE,
                },
                bgcolor={
                    ft.ControlState.DISABLED: ft.Colors.BLACK38,
                    ft.ControlState.HOVERED: "#333333",
                    ft.ControlState.DEFAULT: "#171717",
                },
                shape=ft.RoundedRectangleBorder(radius=10),
                text_style=ft.TextStyle(size=text_size, weight=ft.FontWeight.W_600),
                padding=padding,
                overlay_color=ft.Colors.TRANSPARENT,
                elevation=0,
                animation_duration=200,
            ),
            **kwargs,
        )
