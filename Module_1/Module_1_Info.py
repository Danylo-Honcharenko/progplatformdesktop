import flet as ft
from parts.button import Button
import romanify
import questline
from Module_1.Module_1_Tasks import *


class Changer:
    def __init__(self, page: ft.Page, number: int, name: str):
        self.number = number
        self.roman_number = romanify.romanify(self.number)
        self.page = page
        self.name = name

    def create_changer(self):
        if (self.number == 101):
            return ft.Column(
                controls=[
                    Button('to Lobby', on_click=lambda e: questline.quest(self.page, self.name), padding=20),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.END,
            )
        elif (self.number == 111):
            return ft.Column(
                controls=[
                    Button('to Exercise', on_click=lambda e: TaskPage(self.page, self.name, selected_index=0), text_size=24, padding=20),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.END
            )
        else:
            return ft.Column(
                controls=[
                    Button(f'{self.roman_number}', on_click=lambda e: InfoPage(self.page, self.name, selected_index=self.number), text_size=24, padding=0, width=50, height=50),
                    ft.Text(f'Страница {self.number}', size=12)  # Текст под кнопкой
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            )


class InfoPage:
    def __init__(self, page: ft.Page, name: str, selected_index: int):
        self.page = page
        self.name = name
        self.selected_index = selected_index
        self.setup_page()

    def setup_page(self):
        self.page.clean()

        self.page.title = "PyLearn"

        nav_container = ft.Container(
            content=ft.Row(
                controls=[
                    Changer(self.page, 101, name=self.name).create_changer(),
                    Changer(self.page, 1, name=self.name).create_changer(),
                    Changer(self.page, 2, name=self.name).create_changer(),
                    Changer(self.page, 3, name=self.name).create_changer(),
                    Changer(self.page, 4, name=self.name).create_changer(),
                    Changer(self.page, 5, name=self.name).create_changer(),
                    Changer(self.page, 111, name=self.name).create_changer(),
                ],
                alignment=ft.MainAxisAlignment.CENTER
            ),
            bgcolor=ft.Colors.BLUE_50,
            border_radius=10,
            padding=20,
        )

        doc_container = ft.Container(
            content=self.get_content(),
            bgcolor=ft.Colors.BLUE_50,
            border_radius=10,
            expand=True,
            width=self.page.width,
            padding=20
        )

        content = ft.Column(
            [
                doc_container,
                ft.Divider(height=24, color='Black'),
                nav_container
            ],
            expand=True,
        )
        self.page.add(content)

    def get_content(self):
        if self.selected_index == 1:
            return ft.Column(
                [
                    ft.Text(f"Основы программирования на Python: Переменные и типы данных", size=24,
                            weight=ft.FontWeight.BOLD),
                    ft.Divider(height=24, color=ft.Colors.BLACK),
                    ft.Text(f"Что такое Python?", size=20, weight=ft.FontWeight.BOLD),
                    ft.Text(
                        f"Python — это высокоуровневый язык программирования с простой и читаемой синтаксической структурой. Он подходит как для начинающих, так и для опытных программистов. Python используется в различных областях, включая веб-разработку, анализ данных, искусственный интеллект и автоматизацию.",
                        size=16),
                    ft.Text(
                        f"Высокоуровневый язык программирования — это язык, который ближе к человеческому мышлению и далёк от языка машины. Программисту не нужно заботиться о том, как конкретно его код будет выполняться на аппаратном уровне (например, управлять памятью или процессором). Python скрывает сложные детали работы компьютера, позволяя сосредоточиться на написании логики программы.",
                        size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text('Пример', style=ft.TextThemeStyle.TITLE_MEDIUM, color=ft.Colors.WHITE, size=20),
                                ft.Row(
                                    [
                                        ft.Text('print', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('(', size=16, color=ft.Colors.WHITE),
                                        ft.Text('"Hello, World"', size=16, color=ft.Colors.GREEN),
                                        ft.Text(')', size=16, color=ft.Colors.WHITE),
                                    ],
                                    spacing=2
                                )
                            ]
                        ),
                        padding=10,
                        margin=ft.margin.all(20),
                        border_radius=10,
                        bgcolor=ft.Colors.BLACK87,
                        border=ft.border.all(2, ft.Colors.GREEN_200),
                    ),
                    ft.Text(f"Вот как на Python можно легко вывести текст на экран.", size=16)
                ],
            )
        elif self.selected_index == 2:
            return ft.Column(
                [
                    ft.Text(f"Переменные", size=24, weight=ft.FontWeight.BOLD),
                    ft.Divider(height=24, color=ft.Colors.BLACK),
                    ft.Text(
                        f'Переменная — это способ дать имя данным, которые мы хотим использовать в программе. Она позволяет компьютеру "запомнить" значение, которое мы можем использовать позже.',
                        size=16),
                    ft.Text(
                        f'Пример из реальной жизни: Представьте себе коробку, на которой вы написали имя: "Карандаши". Эта коробка может содержать 5 карандашей. Коробка — это переменная, надпись "Карандаши" — это имя переменной, а содержимое (5 карандашей) — это значение переменной.',
                        size=16),
                    ft.Text(f'Объявление переменной', size=20, weight=ft.FontWeight.BOLD),
                    ft.Text(
                        f'В Python, чтобы создать переменную, просто напишите её имя, поставьте знак равенства (=) и укажите значение:',
                        size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text(f'имя_переменной = значение', size=16, color=ft.Colors.WHITE),
                                ft.Divider(height=12, color=ft.Colors.WHITE),
                                ft.Row(
                                    [
                                        ft.Text('name =', size=16, color=ft.Colors.WHITE),
                                        ft.Text('"Anna"', size=16, color=ft.Colors.GREEN),
                                    ]
                                ),
                                ft.Row(
                                    [
                                        ft.Text('age =', size=16, color=ft.Colors.WHITE),
                                        ft.Text('18', size=16, color=ft.Colors.LIGHT_BLUE),
                                    ]
                                )
                            ]
                        ),
                        padding=10,
                        margin=ft.margin.all(10),
                        border_radius=10,
                        bgcolor=ft.Colors.BLACK87,
                        border=ft.border.all(2, ft.Colors.GREEN_200),
                    ),
                ],
            )
        elif self.selected_index == 3:
            return ft.Column(
                [
                    ft.Text(f"Правила названия переменных в Python", size=24, weight=ft.FontWeight.BOLD),
                    ft.Divider(height=24, color=ft.Colors.BLACK),
                    ft.Text(
                        f'Чтобы код был понятным, читаемым и не вызывал ошибок, важно следовать определённым правилам и рекомендациям при именовании переменных.',
                        size=16),
                    ft.Text(f'Синтаксические правила (обязательные)', size=20, weight=ft.FontWeight.BOLD),
                    ft.Text(
                        f'Эти правила встроены в язык Python, и их нарушение вызовет ошибку:',
                        size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text('Имя переменной должно начинаться с буквы или символа подчёркивания (_).',
                                        size=16, weight=ft.FontWeight.BOLD),
                                ft.Text('• Правильно: имя, _время', size=16),
                                ft.Text('• Не правильно: 1переменная, @значение', size=16),
                            ],
                        ),
                        margin=ft.margin.only(left=10),
                        padding=10,
                        border_radius=10,
                        bgcolor=ft.Colors.AMBER_50,
                        border=ft.border.all(2, ft.Colors.AMBER_200),
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text(
                                    'Остальная часть имени может содержать только буквы, цифры и символ подчёркивания (_).',
                                    size=16, weight=ft.FontWeight.BOLD),
                                ft.Text('• Правильно: скорость_машины, x1', size=16),
                                ft.Text('• Не правильно: скорость-машины, x@', size=16),
                            ],
                        ),
                        margin=ft.margin.only(left=10),
                        padding=10,
                        border_radius=10,
                        bgcolor=ft.Colors.AMBER_50,
                        border=ft.border.all(2, ft.Colors.AMBER_200),
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text('Имя переменной чувствительно к регистру.',
                                        size=16, weight=ft.FontWeight.BOLD),
                                ft.Text('• переменная и Переменная — это разные переменные', size=16),
                            ],
                        ),
                        margin=ft.margin.only(left=10),
                        padding=10,
                        border_radius=10,
                        bgcolor=ft.Colors.AMBER_50,
                        border=ft.border.all(2, ft.Colors.AMBER_200),
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text('Имя переменной не должно совпадать с ключевыми словами Python.',
                                        size=16, weight=ft.FontWeight.BOLD),
                                ft.Text(
                                    'Ключевые слова — это зарезервированные слова языка, такие как if, for, while, class, def и др.',
                                    size=16),
                                ft.Text('• Неправильно: for = 10, class = "Пример"', size=16),
                            ],
                        ),
                        margin=ft.margin.only(left=10),
                        padding=10,
                        border_radius=10,
                        bgcolor=ft.Colors.AMBER_50,
                        border=ft.border.all(2, ft.Colors.AMBER_200),
                    ),
                    ft.Text(f'Рекомендации по стилю (рекомендуемые)', size=20, weight=ft.FontWeight.BOLD),
                    ft.Text(
                        f'Эти рекомендации улучшат читаемость и поддержку вашего кода:',
                        size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text('Используйте осмысленные имена.',
                                        size=16, weight=ft.FontWeight.BOLD),
                                ft.Text(
                                    '• Хорошо: возраст, скорость_автомобиля, сумма_покупок',
                                    size=16),
                                ft.Text('• Плохо: x, y, data1 (если это не временные переменные)', size=16),
                            ],
                        ),
                        margin=ft.margin.only(left=10),
                        padding=10,
                        border_radius=10,
                        bgcolor=ft.Colors.AMBER_50,
                        border=ft.border.all(2, ft.Colors.AMBER_200),
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text('Используйте нижний регистр и подчёркивания для разделения слов.',
                                        size=16, weight=ft.FontWeight.BOLD),
                                ft.Text(
                                    '• Хорошо: имя_пользователя, максимальная_скорость',
                                    size=16),
                                ft.Text('• Плохо: имяПользователя, максСкорость', size=16),
                            ],
                        ),
                        margin=ft.margin.only(left=10),
                        padding=10,
                        border_radius=10,
                        bgcolor=ft.Colors.AMBER_50,
                        border=ft.border.all(2, ft.Colors.AMBER_200),
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text('Не используйте имена, начинающиеся и заканчивающиеся двойным подчёркиванием.',
                                        size=16, weight=ft.FontWeight.BOLD),
                                ft.Text(
                                    'Такие имена зарезервированы для встроенных методов Python (например, __init__, __str__).',
                                    size=16),
                                ft.Text('• Неправильно: __моя_переменная__', size=16),
                            ],
                        ),
                        margin=ft.margin.only(left=10),
                        padding=10,
                        border_radius=10,
                        bgcolor=ft.Colors.AMBER_50,
                        border=ft.border.all(2, ft.Colors.AMBER_200),
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text('Избегайте слишком длинных имён.',
                                        size=16, weight=ft.FontWeight.BOLD),
                                ft.Text(
                                    'Имя должно быть понятным, но не чрезмерно длинным.',
                                    size=16),
                                ft.Text('• Хорошо: скорость_авто', size=16),
                                ft.Text('• Плохо: скорость_движения_автомобиля_по_городу_в_километрах_в_час', size=16),
                            ],
                        ),
                        margin=ft.margin.only(left=10),
                        padding=10,
                        border_radius=10,
                        bgcolor=ft.Colors.AMBER_50,
                        border=ft.border.all(2, ft.Colors.AMBER_200),
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text('Используйте английский язык для универсальности.',
                                        size=16, weight=ft.FontWeight.BOLD),
                                ft.Text(
                                    'Если ваш код может быть использован другими программистами, лучше именовать переменные на английском.',
                                    size=16),
                                ft.Text('• Хорошо: user_name, max_speed', size=16),
                                ft.Text('• Плохо: имя_пользователя, макс_скорость', size=16),
                            ],
                        ),
                        margin=ft.margin.only(left=10),
                        padding=10,
                        border_radius=10,
                        bgcolor=ft.Colors.AMBER_50,
                        border=ft.border.all(2, ft.Colors.AMBER_200),
                    ),
                ],
                scroll=ft.ScrollMode.ALWAYS
            )
        elif self.selected_index == 4:
            return ft.Column(
                [
                    ft.Text(f"Типы данных", size=24, weight=ft.FontWeight.BOLD),
                    ft.Divider(height=24, color=ft.Colors.BLACK),
                    ft.Text(
                        f'В Python данные имеют разные типы. Это позволяет хранить, обрабатывать и использовать информацию по-разному.',
                        size=16),
                    ft.Text(f'Основные типы данных:', size=20, weight=ft.FontWeight.BOLD),
                    ft.Text(
                        f'Целые числа (int): Используются для хранения целых чисел, например, количества предметов или возраста.',
                        size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Row(
                                    [
                                        ft.Text('apples =', size=16, color=ft.Colors.WHITE),
                                        ft.Text('3', size=16, color=ft.Colors.LIGHT_BLUE),
                                    ]
                                )
                            ]
                        ),
                        padding=10,
                        margin=ft.margin.all(10),
                        border_radius=10,
                        bgcolor=ft.Colors.BLACK87,
                        border=ft.border.all(2, ft.Colors.GREEN_200),
                    ),
                    ft.Text(
                        f'Числа с плавающей точкой (float): Используются для хранения чисел с дробной частью, таких как вес или рост.',
                        size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Row(
                                    [
                                        ft.Text('temperature =', size=16, color=ft.Colors.WHITE),
                                        ft.Text('36.6', size=16, color=ft.Colors.LIGHT_BLUE),
                                    ]
                                )
                            ]
                        ),
                        padding=10,
                        margin=ft.margin.all(10),
                        border_radius=10,
                        bgcolor=ft.Colors.BLACK87,
                        border=ft.border.all(2, ft.Colors.GREEN_200),
                    ),
                    ft.Text(
                        f"""Строки (str): Хранят текстовую информацию. Строки заключаются в одинарные (') или двойные (") кавычки.""",
                        size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Row(
                                    [
                                        ft.Text('name =', size=16, color=ft.Colors.WHITE),
                                        ft.Text('"Anna"', size=16, color=ft.Colors.GREEN),
                                    ]
                                )
                            ]
                        ),
                        padding=10,
                        margin=ft.margin.all(10),
                        border_radius=10,
                        bgcolor=ft.Colors.BLACK87,
                        border=ft.border.all(2, ft.Colors.GREEN_200),
                    ),
                    ft.Text(
                        f'Логические значения (bool): Используются для проверки условий и могут быть только двух значений: True (истина) или False (ложь).',
                        size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Row(
                                    [
                                        ft.Text('is_day =', size=16, color=ft.Colors.WHITE),
                                        ft.Text('True', size=16, color=ft.Colors.YELLOW),
                                    ]
                                )
                            ]
                        ),
                        padding=10,
                        margin=ft.margin.all(10),
                        border_radius=10,
                        bgcolor=ft.Colors.BLACK87,
                        border=ft.border.all(2, ft.Colors.GREEN_200),
                    ),
                    ft.Text(
                        f'Узнаём тип данных переменной:',
                        size=20, weight=ft.FontWeight.BOLD),
                    ft.Text(
                        f'Чтобы узнать, к какому типу относится значение переменной, используйте функцию type():',
                        size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Row(
                                    [
                                        ft.Text('number =', size=16, color=ft.Colors.WHITE),
                                        ft.Text('16', size=16, color=ft.Colors.LIGHT_BLUE),
                                    ]
                                ),
                                ft.Row(
                                    [
                                        ft.Text('text =', size=16, color=ft.Colors.WHITE),
                                        ft.Text('"Anna"', size=16, color=ft.Colors.GREEN),
                                    ]
                                ),
                                ft.Row(
                                    [
                                        ft.Text('is_day =', size=16, color=ft.Colors.WHITE),
                                        ft.Text('True', size=16, color=ft.Colors.YELLOW),
                                    ]
                                ),
                                ft.Divider(height=12, color=ft.Colors.WHITE),
                                ft.Row(
                                    [
                                        ft.Text('print', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('(', size=16, color=ft.Colors.WHITE),
                                        ft.Text('type', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('( number ) )', size=16, color=ft.Colors.WHITE),
                                        ft.Text("   <class 'int'>", size=16, color=ft.Colors.WHITE70),
                                    ],
                                    spacing=2
                                ),
                                ft.Row(
                                    [
                                        ft.Text('print', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('(', size=16, color=ft.Colors.WHITE),
                                        ft.Text('type', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('( name ) )', size=16, color=ft.Colors.WHITE),
                                        ft.Text("   <class 'str'>", size=16, color=ft.Colors.WHITE70),
                                    ],
                                    spacing=2
                                ),
                                ft.Row(
                                    [
                                        ft.Text('print', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('(', size=16, color=ft.Colors.WHITE),
                                        ft.Text('type', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('( is_day ) )', size=16, color=ft.Colors.WHITE),
                                        ft.Text("   <class 'bool'>", size=16, color=ft.Colors.WHITE70),
                                    ],
                                    spacing=2
                                ),
                            ]
                        ),
                        padding=10,
                        margin=ft.margin.all(10),
                        border_radius=10,
                        bgcolor=ft.Colors.BLACK87,
                        border=ft.border.all(2, ft.Colors.GREEN_200),
                    ),
                ],
                scroll=ft.ScrollMode.ALWAYS
            )
        elif self.selected_index == 5:
            return ft.Column(
                [
                    ft.Text(f"Ввод и вывод данных. Простейшие операторы обработки переменных", size=24,
                            weight=ft.FontWeight.BOLD),
                    ft.Divider(height=24, color=ft.Colors.BLACK),
                    ft.Text('Вывод данных.',
                            size=20, weight=ft.FontWeight.BOLD),
                    ft.Text('Вывод данных осуществляется с помощью функции print().',
                            size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Row(
                                    [
                                        ft.Text('name = ', size=16, color=ft.Colors.WHITE),
                                        ft.Text('"Anna"', size=16, color=ft.Colors.GREEN),
                                    ],
                                    spacing=2
                                ),
                                ft.Row(
                                    [
                                        ft.Text('print', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('(', size=16, color=ft.Colors.WHITE),
                                        ft.Text('"Hello,"', size=16, color=ft.Colors.GREEN),
                                        ft.Text(', name )', size=16, color=ft.Colors.WHITE),
                                        ft.Text("   # Hello, Anna", size=16, color=ft.Colors.WHITE70),
                                    ],
                                    spacing=2
                                ),
                            ]
                        ),
                        padding=10,
                        margin=ft.margin.all(20),
                        border_radius=10,
                        bgcolor=ft.Colors.BLACK87,
                        border=ft.border.all(2, ft.Colors.GREEN_200),
                    ),
                    ft.Text('Ввод данных.',
                            size=20, weight=ft.FontWeight.BOLD),
                    ft.Text(
                        'Для ввода данных используется функция input(). Она всегда возвращает строку, даже если вы ввели число.',
                        size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Row(
                                    [
                                        ft.Text('age = ', size=16, color=ft.Colors.WHITE),
                                        ft.Text('input', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('(', size=16, color=ft.Colors.WHITE),
                                        ft.Text('"How old are you?"', size=16, color=ft.Colors.GREEN),
                                        ft.Text(')', size=16, color=ft.Colors.WHITE),
                                    ],
                                    spacing=2
                                ),
                                ft.Row(
                                    [
                                        ft.Text('print', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('(', size=16, color=ft.Colors.WHITE),
                                        ft.Text('"Your age is: "', size=16, color=ft.Colors.GREEN),
                                        ft.Text(', age )', size=16, color=ft.Colors.WHITE),
                                    ],
                                    spacing=2
                                ),
                            ]
                        ),
                        padding=10,
                        margin=ft.margin.all(20),
                        border_radius=10,
                        bgcolor=ft.Colors.BLACK87,
                        border=ft.border.all(2, ft.Colors.GREEN_200),
                    ),
                    ft.Text(
                        'Чтобы преобразовать введённое число в целое, используйте int():',
                        size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Row(
                                    [
                                        ft.Text('age = ', size=16, color=ft.Colors.WHITE),
                                        ft.Text('int', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('(', size=16, color=ft.Colors.WHITE),
                                        ft.Text('input', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('(', size=16, color=ft.Colors.WHITE),
                                        ft.Text('"How old are you?"', size=16, color=ft.Colors.GREEN),
                                        ft.Text(') )', size=16, color=ft.Colors.WHITE),
                                    ],
                                    spacing=2
                                ),
                                ft.Row(
                                    [
                                        ft.Text('print', size=16, color=ft.Colors.BLUE_200),
                                        ft.Text('(', size=16, color=ft.Colors.WHITE),
                                        ft.Text('"Your age next year will be: "', size=16, color=ft.Colors.GREEN),
                                        ft.Text(', age + 1 )', size=16, color=ft.Colors.WHITE),
                                    ],
                                    spacing=2
                                ),
                            ]
                        ),
                        padding=10,
                        margin=ft.margin.all(20),
                        border_radius=10,
                        bgcolor=ft.Colors.BLACK87,
                        border=ft.border.all(2, ft.Colors.GREEN_200),
                    ),
                    ft.Text(
                        'Можно использовать преобразование и в другие типы данных, используя похожую на int() функцию, используя вместо int желаемый тип данных, например: str(), float()',
                        size=16),
                    ft.Text('Простейшие операторы обработки переменных.',
                            size=20, weight=ft.FontWeight.BOLD),
                    ft.Text(
                        'В Python переменные можно изменять и обрабатывать с помощью операторов. Рассмотрим основные операторы, которые помогут выполнить задания.',
                        size=16),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text('Арифметические операторы',
                                        size=20, weight=ft.FontWeight.BOLD),
                                ft.Text(
                                    '• Сложение (+):',
                                    size=16),
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.Row(
                                                [
                                                    ft.Text('a =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('5', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('b =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('3', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('result =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('a + b', size=16, color=ft.Colors.LIGHT_BLUE),
                                                    ft.Text("   # 8", size=16, color=ft.Colors.WHITE70),
                                                ],
                                                spacing=2
                                            ),
                                        ]
                                    ),
                                    padding=10,
                                    margin=ft.margin.all(10),
                                    border_radius=10,
                                    bgcolor=ft.Colors.BLACK87,
                                    border=ft.border.all(2, ft.Colors.GREEN_200),
                                ),
                                ft.Text(
                                    '• Вычетание (-):',
                                    size=16),
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.Row(
                                                [
                                                    ft.Text('a =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('5', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('b =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('3', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('result =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('a - b', size=16, color=ft.Colors.LIGHT_BLUE),
                                                    ft.Text("   # 2", size=16, color=ft.Colors.WHITE70),
                                                ],
                                                spacing=2
                                            ),
                                        ]
                                    ),
                                    padding=10,
                                    margin=ft.margin.all(10),
                                    border_radius=10,
                                    bgcolor=ft.Colors.BLACK87,
                                    border=ft.border.all(2, ft.Colors.GREEN_200),
                                ),
                                ft.Text(
                                    '• Умножение (*):',
                                    size=16),
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.Row(
                                                [
                                                    ft.Text('a =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('5', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('b =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('3', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('result =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('a * b', size=16, color=ft.Colors.LIGHT_BLUE),
                                                    ft.Text("   # 15", size=16, color=ft.Colors.WHITE70),
                                                ],
                                                spacing=2
                                            ),
                                        ]
                                    ),
                                    padding=10,
                                    margin=ft.margin.all(10),
                                    border_radius=10,
                                    bgcolor=ft.Colors.BLACK87,
                                    border=ft.border.all(2, ft.Colors.GREEN_200),
                                ),
                                ft.Text(
                                    '• Деление (/):',
                                    size=16),
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.Row(
                                                [
                                                    ft.Text('a =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('5', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('b =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('2', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('result =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('a / b', size=16, color=ft.Colors.LIGHT_BLUE),
                                                    ft.Text("   # 2.5", size=16, color=ft.Colors.WHITE70),
                                                ],
                                                spacing=2
                                            ),
                                        ]
                                    ),
                                    padding=10,
                                    margin=ft.margin.all(10),
                                    border_radius=10,
                                    bgcolor=ft.Colors.BLACK87,
                                    border=ft.border.all(2, ft.Colors.GREEN_200),
                                ),
                                ft.Text(
                                    '• Остаток от деления (%):',
                                    size=16),
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.Row(
                                                [
                                                    ft.Text('a =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('5', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('b =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('2', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('result =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('a % b', size=16, color=ft.Colors.LIGHT_BLUE),
                                                    ft.Text("   # 1", size=16, color=ft.Colors.WHITE70),
                                                ],
                                                spacing=2
                                            ),
                                        ]
                                    ),
                                    padding=10,
                                    margin=ft.margin.all(10),
                                    border_radius=10,
                                    bgcolor=ft.Colors.BLACK87,
                                    border=ft.border.all(2, ft.Colors.GREEN_200),
                                ),
                                ft.Text(
                                    '• Целочисленное деление (//):',
                                    size=16),
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.Row(
                                                [
                                                    ft.Text('a =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('5', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('b =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('2', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('result =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('a // b', size=16, color=ft.Colors.LIGHT_BLUE),
                                                    ft.Text("   # 2", size=16, color=ft.Colors.WHITE70),
                                                ],
                                                spacing=2
                                            ),
                                        ]
                                    ),
                                    padding=10,
                                    margin=ft.margin.all(10),
                                    border_radius=10,
                                    bgcolor=ft.Colors.BLACK87,
                                    border=ft.border.all(2, ft.Colors.GREEN_200),
                                ),
                                ft.Text(
                                    '•  Возведение в степень (**):',
                                    size=16),
                                ft.Container(
                                    content=ft.Column(
                                        [
                                            ft.Row(
                                                [
                                                    ft.Text('a =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('5', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('b =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('2', size=16, color=ft.Colors.LIGHT_BLUE),
                                                ],
                                                spacing=2
                                            ),
                                            ft.Row(
                                                [
                                                    ft.Text('result =', size=16, color=ft.Colors.WHITE),
                                                    ft.Text('a ** b', size=16, color=ft.Colors.LIGHT_BLUE),
                                                    ft.Text("   # 25", size=16, color=ft.Colors.WHITE70),
                                                ],
                                                spacing=2
                                            ),
                                        ]
                                    ),
                                    padding=10,
                                    margin=ft.margin.all(10),
                                    border_radius=10,
                                    bgcolor=ft.Colors.BLACK87,
                                    border=ft.border.all(2, ft.Colors.GREEN_200),
                                ),
                            ],
                        ),
                        margin=ft.margin.only(left=10, right=10),
                        padding=10,
                        border_radius=10,
                        bgcolor=ft.Colors.AMBER_50,
                        border=ft.border.all(2, ft.Colors.AMBER_200),
                    ),

                ],
                scroll=ft.ScrollMode.ALWAYS
            )


def module_1_info(page: ft.Page, name: str):
    page.vertical_alignment = ft.MainAxisAlignment.START
    InfoPage(page, name, selected_index=1)
