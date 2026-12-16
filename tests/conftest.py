import pytest

from models.user_repository import UserRepository


class FakeView:
    def __init__(self):
        self.messages = []
        self.content = []
        self.built = None
        self.courses = None

    def show_message(self, title, text):
        self.messages.append((title, text))

    def show_content(self, text):
        self.content.append(text)

    def show_courses(self, titles):
        self.courses = titles

    def build(self, chapters, progress):
        self.built = (chapters, progress)


class FakeNavigator:
    def __init__(self):
        self.calls = []

    def show_lobby(self, name):
        self.calls.append(('lobby', name))

    def show_registration(self):
        self.calls.append(('registration',))

    def show_login(self):
        self.calls.append(('login',))

    def show_quest(self, name):
        self.calls.append(('quest', name))

    def show_module_1(self, name):
        self.calls.append(('module1', name))

    def logout(self):
        self.calls.append(('logout',))


@pytest.fixture
def users(tmp_path):
    return UserRepository(str(tmp_path / 'users.db'))


@pytest.fixture
def view():
    return FakeView()


@pytest.fixture
def nav():
    return FakeNavigator()
