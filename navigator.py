import flet as ft

from models.user_repository import UserRepository
from components.window import set_login_window, set_main_window
from presenters.login_presenter import LoginPresenter
from presenters.main_presenter import MainPresenter
from presenters.quest_presenter import QuestPresenter
from presenters.registration_presenter import RegistrationPresenter
from views.login_view import LoginView
from views.main_view import MainView
from views.quest_view import QuestView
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
        # После входа: увеличиваем окно и открываем главный экран
        self.page.clean()
        set_main_window(self.page)
        self.show_lobby(name)

    def show_lobby(self, name: str):
        # Главный экран с меню, размер окна не меняется
        self.page.clean()
        view = MainView(self.page)
        view.presenter = MainPresenter(view, self, name)
        view.build()

    def show_quest(self, name: str):
        self.page.clean()
        view = QuestView(self.page)
        view.presenter = QuestPresenter(view, self.users, self, name)
        view.presenter.start()

    def show_module_1(self, name: str):
        # Уроки пока не в MVP. Импорт здесь: Module_1_Info импортирует navigator
        from Module_1.Module_1_Info import module_1_info
        self.page.clean()
        module_1_info(self.page, name)

    def logout(self):
        self.page.clean()
        set_login_window(self.page)
        self.show_login()
