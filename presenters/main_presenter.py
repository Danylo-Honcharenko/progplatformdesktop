COURSES = ['Python']


class MainPresenter:
    """Экран с боковым меню. Ключи пунктов задаёт View."""

    def __init__(self, view, navigator, name: str):
        self.view = view
        self.navigator = navigator
        self.name = name

    def on_menu(self, key: str):
        if key == 'profile':
            self.view.show_content(f"Профиль")
        elif key == 'settings':
            self.view.show_content(f"Настройки")
        elif key == 'courses':
            self.view.show_courses(COURSES)
        else:
            raise ValueError(f"Неизвестный пункт меню: {key}")

    def on_course(self, title: str):
        if title == 'Python':
            self.navigator.show_quest(self.name)
        else:
            raise ValueError(f"Неизвестный курс: {title}")

    def on_logout(self):
        self.navigator.logout()
