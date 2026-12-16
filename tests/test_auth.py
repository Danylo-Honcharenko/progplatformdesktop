import os
import tempfile
import unittest

from models.user_repository import UserRepository
from presenters.login_presenter import LoginPresenter
from presenters.registration_presenter import RegistrationPresenter


class FakeView:
    def __init__(self):
        self.messages = []

    def show_message(self, title, text):
        self.messages.append((title, text))


class FakeNavigator:
    def __init__(self):
        self.calls = []

    def show_lobby(self, name):
        self.calls.append(('main', name))

    def show_registration(self):
        self.calls.append(('registration',))

    def show_login(self):
        self.calls.append(('login',))


class AuthTest(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp()
        os.close(fd)
        self.users = UserRepository(self.path)
        self.view = FakeView()
        self.nav = FakeNavigator()

    def tearDown(self):
        os.remove(self.path)

    def test_repository_find(self):
        self.assertIsNone(self.users.find('a', 'b'))
        self.users.add('a', 'b')
        self.assertEqual(self.users.find('a', 'b'), 'a')
        self.assertIsNone(self.users.find('a', 'x'))

    def test_login_ok_opens_main(self):
        self.users.add('a', 'b')
        LoginPresenter(self.view, self.users, self.nav).on_login('a', 'b')
        self.assertEqual(self.nav.calls, [('main', 'a')])
        self.assertEqual(self.view.messages, [])

    def test_login_wrong_password(self):
        self.users.add('a', 'b')
        LoginPresenter(self.view, self.users, self.nav).on_login('a', 'x')
        self.assertEqual(self.nav.calls, [])
        self.assertEqual(self.view.messages[0][0], "Ошибка")

    def test_register_mismatch_and_empty(self):
        p = RegistrationPresenter(self.view, self.users, self.nav)
        p.on_register('a', 'b', 'c')
        p.on_register('', '', '')
        self.assertEqual([m[1] for m in self.view.messages],
                         ["Пароли не совпадают!", "Заполните все поля!"])
        self.assertIsNone(self.users.find('a', 'b'))

    def test_register_ok(self):
        RegistrationPresenter(self.view, self.users, self.nav).on_register('a', 'b', 'b')
        self.assertEqual(self.view.messages[0][0], "Успех")
        self.assertEqual(self.users.find('a', 'b'), 'a')


if __name__ == '__main__':
    unittest.main()
