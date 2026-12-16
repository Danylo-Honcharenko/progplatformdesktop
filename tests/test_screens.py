import pytest

from presenters.main_presenter import MainPresenter
from presenters.quest_presenter import CHAPTERS, QuestPresenter


@pytest.fixture(autouse=True)
def user(users):
    users.add('a', 'b')


def test_default_progress(users):
    assert users.get_progress('a', 1) == [1, 0, 0, 0]
    with pytest.raises(LookupError):
        users.get_progress('nobody', 1)
    with pytest.raises(ValueError):
        users.get_progress('a', 4)


def test_menu(view, nav):
    p = MainPresenter(view, nav, 'a')
    p.on_menu('profile')
    p.on_menu('settings')
    p.on_menu('courses')
    assert view.courses == ['Python']
    assert nav.calls == []
    p.on_course('Python')
    p.on_logout()
    assert view.content == ["Профиль", "Настройки"]
    assert nav.calls == [('quest', 'a'), ('logout',)]


def test_quest(users, view, nav):
    p = QuestPresenter(view, users, nav, 'a')
    p.start()
    chapters, progress = view.built
    assert chapters == CHAPTERS
    assert progress == [[1, 0, 0, 0]] * 3
    p.on_open_module(1)
    p.on_open_module(2)  # экрана модуля 2 пока нет, ничего не происходит
    p.on_lobby()
    assert nav.calls == [('module1', 'a'), ('lobby', 'a')]
