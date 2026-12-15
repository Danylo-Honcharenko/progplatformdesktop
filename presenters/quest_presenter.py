from dataclasses import dataclass


@dataclass
class ChapterInfo:
    number: int
    title: str
    description: str
    enabled: bool


# Модули 2 и 3 пока закрыты
CHAPTERS = [
    ChapterInfo(1, "Модуль 1: Введение в основы программирования",
                "     Здесь мы познакомимся с базовыми концепциями программирования и терминологией, создадим простейшие программы с использованием переменных и типов данных",
                True),
    ChapterInfo(2, "Модуль 2: Управляющие конструкции",
                "    Здесь мы научимся использоваться условия и циклы для управления потоком выполнения программы",
                False),
    ChapterInfo(3, "Модуль 3: Функции и базовая работа с данными",
                "    Здесь мы обучимся структуре и использованию функций для упрощения кода, работе с коллекциями данных",
                False),
]


class QuestPresenter:
    def __init__(self, view, users, navigator, name: str):
        self.view = view
        self.users = users
        self.navigator = navigator
        self.name = name

    def start(self):
        progress = [self.users.get_progress(self.name, c.number) for c in CHAPTERS]
        self.view.build(CHAPTERS, progress)

    def on_open_module(self, number: int):
        if number == 1:
            self.navigator.show_module_1(self.name)

    def on_lobby(self):
        self.navigator.show_lobby(self.name)
