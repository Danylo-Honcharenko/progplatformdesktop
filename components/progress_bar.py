import flet as ft


def create_progress_bar(result, width=230):
    """Одна полоса прогресса: result — список состояний блоков (0, 1 или 2)."""
    value = sum(result) / (2 * len(result)) if result else 0
    return ft.ProgressBar(
        value=value,
        width=width,
        height=20,
        bar_height=20,
        color=ft.Colors.GREEN,
        bgcolor=ft.Colors.GREY_300,
        border_radius=10,
    )
