class RegistrationPresenter:
    def __init__(self, view, users, navigator):
        self.view = view
        self.users = users
        self.navigator = navigator

    def on_register(self, name: str, password: str, confirm: str):
        if password != confirm:
            self.view.show_message("Ошибка", "Пароли не совпадают!")
        elif not name or not password:
            self.view.show_message("Ошибка", "Заполните все поля!")
        else:
            self.users.add(name, password)
            self.view.show_message("Успех", f"Регистрация успешна! Добро пожаловать, {name}!")

    def on_login(self):
        self.navigator.show_login()
