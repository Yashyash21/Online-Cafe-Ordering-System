class UserAccount:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, username, password):
        return self.username == username and self.password == password

    @staticmethod
    def load_users():
        users = {}
        try:
            with open("users.txt", "r") as file:
                for line in file:
                    uname, pwd = line.strip().split(',')
                    users[uname] = pwd
        except FileNotFoundError:
            pass
        return users

    @staticmethod
    def save_user(username, password):
        with open("users.txt", "a") as file:
            file.write(f"{username},{password}\n")


class Customer(UserAccount):
    def __init__(self, username, password):
        super().__init__(username, password)
        self.orders = []


class Admin(UserAccount):
    def __init__(self, username, password):
        super().__init__(username, password)