from presenters.login_presenter import LoginPresenter
from presenters.registration_presenter import RegistrationPresenter


def test_repository_find(users):
    assert users.find('a', 'b') is None
    users.add('a', 'b')
    assert users.find('a', 'b') == 'a'
    assert users.find('a', 'x') is None


def test_login_ok_opens_main(users, view, nav):
    users.add('a', 'b')
    LoginPresenter(view, users, nav).on_login('a', 'b')
    assert nav.calls == [('lobby', 'a')]
    assert view.messages == []


def test_login_wrong_password(users, view, nav):
    users.add('a', 'b')
    LoginPresenter(view, users, nav).on_login('a', 'x')
    assert nav.calls == []
    assert view.messages[0][0] == "Ошибка"


def test_register_mismatch_and_empty(users, view, nav):
    p = RegistrationPresenter(view, users, nav)
    p.on_register('a', 'b', 'c')
    p.on_register('', '', '')
    assert [m[1] for m in view.messages] == ["Пароли не совпадают!", "Заполните все поля!"]
    assert users.find('a', 'b') is None


def test_register_ok(users, view, nav):
    RegistrationPresenter(view, users, nav).on_register('a', 'b', 'b')
    assert view.messages[0][0] == "Успех"
    assert users.find('a', 'b') == 'a'
