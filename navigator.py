import flet as ft

from models.user_repository import UserRepository
from parts.window import set_main_window
from presenters.login_presenter import LoginPresenter
from presenters.registration_presenter import RegistrationPresenter
from views.login_view import LoginView
from views.registration_view import RegistrationView


class Navigator:
    """Собирает экран из View, Presenter и Model и показывает его."""

    def __init__(self, page: ft.Page, users: UserRepository = None):
        self.page = page
        self.users = users or UserRepository()

    def show_login(self):
        self.page.clean()
        view = LoginView(self.page)
        view.presenter = LoginPresenter(view, self.users, self)
        view.build()

    def show_registration(self):
        self.page.clean()
        view = RegistrationView(self.page)
        view.presenter = RegistrationPresenter(view, self.users, self)
        view.build()

    def show_main(self, name: str):
        # main_window сам импортирует navigator, поэтому импорт здесь
        import main_window
        self.page.clean()
        set_main_window(self.page)
        main_window.start(self.page, name)
