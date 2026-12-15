class MainPresenter:
    """Экран с боковым меню. Ключи пунктов задаёт View."""

    def __init__(self, view, navigator, name: str):
        self.view = view
        self.navigator = navigator
        self.name = name

    def on_menu(self, key: str):
        if key == 'profile':
            self.view.show_content(f"Профиль пользователя: {self.name}")
        elif key == 'achievements':
            self.view.show_content(f"Ачивки пользователя: {self.name}")
        elif key == 'shop':
            self.view.show_content(f"Магазин пользователя: {self.name}")
        elif key == 'quest':
            self.navigator.show_quest(self.name)
        else:
            raise ValueError(f"Неизвестный пункт меню: {key}")

    def on_logout(self):
        self.navigator.logout()
