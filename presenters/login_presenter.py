class LoginPresenter:
    def __init__(self, view, users, navigator):
        self.view = view
        self.users = users
        self.navigator = navigator

    def on_login(self, name: str, password: str):
        user = self.users.find(name, password)
        if user is None:
            self.view.show_message("Ошибка", "Неверные имя или пароль!")
            return
        self.navigator.show_lobby(user)

    def on_registration(self):
        self.navigator.show_registration()
