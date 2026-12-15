import os
import tempfile
import unittest

from models.user_repository import UserRepository
from presenters.main_presenter import MainPresenter
from presenters.quest_presenter import CHAPTERS, QuestPresenter


class FakeView:
    def __init__(self):
        self.content = []
        self.built = None
        self.courses = None

    def show_content(self, text):
        self.content.append(text)

    def show_courses(self, titles):
        self.courses = titles

    def build(self, chapters, progress):
        self.built = (chapters, progress)


class FakeNavigator:
    def __init__(self):
        self.calls = []

    def show_quest(self, name):
        self.calls.append(('quest', name))

    def logout(self):
        self.calls.append(('logout',))

    def show_module_1(self, name):
        self.calls.append(('module1', name))

    def show_lobby(self, name):
        self.calls.append(('lobby', name))


class ScreensTest(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp()
        os.close(fd)
        self.users = UserRepository(self.path)
        self.users.add('a', 'b')
        self.view = FakeView()
        self.nav = FakeNavigator()

    def tearDown(self):
        os.remove(self.path)

    def test_default_progress(self):
        self.assertEqual(self.users.get_progress('a', 1), [1, 0, 0, 0])
        with self.assertRaises(LookupError):
            self.users.get_progress('nobody', 1)
        with self.assertRaises(ValueError):
            self.users.get_progress('a', 4)

    def test_menu(self):
        p = MainPresenter(self.view, self.nav, 'a')
        p.on_menu('profile')
        p.on_menu('settings')
        p.on_menu('courses')
        self.assertEqual(self.view.courses, ['Python'])
        self.assertEqual(self.nav.calls, [])
        p.on_course('Python')
        p.on_logout()
        self.assertEqual(self.view.content, ["Профиль", "Настройки"])
        self.assertEqual(self.nav.calls, [('quest', 'a'), ('logout',)])

    def test_quest(self):
        p = QuestPresenter(self.view, self.users, self.nav, 'a')
        p.start()
        chapters, progress = self.view.built
        self.assertEqual(chapters, CHAPTERS)
        self.assertEqual(progress, [[1, 0, 0, 0]] * 3)
        p.on_open_module(1)
        p.on_open_module(2)  # закрыт, ничего не происходит
        p.on_lobby()
        self.assertEqual(self.nav.calls, [('module1', 'a'), ('lobby', 'a')])


if __name__ == '__main__':
    unittest.main()
