class User:
    count = 0 
    def __init__(self, name: str, login: str, password: str, grade: int):
        self._name = name
        self._login = login
        self._password = password
        self._grade = grade
        if type(self) is User:
            User.count += 1
    
    def show_info(self) -> None:
         print(f"Name: {self._name}, Login: {self._login}")

    @property
    def password(self):
        return "********"
    
    @password.setter
    def password(self, value):
        self._password = value

    @property
    def login(self):
        return self._login
    
    @login.setter
    def login(self, value):
        print("Невозможно изменить логин!")
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        self._name = value

    def __eq__(self, other: "User") -> bool:
        return self._grade == other._grade

    def __lt__(self, other: "User") -> bool:
        return self._grade < other._grade

    def __gt__(self, other: "User") -> bool:
        return self._grade > other._grade


class SuperUser(User):
    count = 0
    
    def __init__(self, name: str, login: str, password: str, role: str, grade: int):
        self._role = role
        super().__init__(name, login, password, grade)
        if type(self) is SuperUser:
            SuperUser.count += 1
    
    def show_info(self) -> None:
        print(f"Name: {self._name}, Login: {self._login}, Role: {self._role}")

    @property
    def grade(self):
        return self._grade
    
    @grade.setter
    def grade(self, value):
        self._grade = value


user1 = User('Paul McCartney', 'paul', '1234', 3)
user2 = User('George Harrison', 'george', '5678', 2)
user3 = User('Richard Starkey', 'ringo', '8523', 3)
admin = SuperUser('John Lennon', 'john', '0000', 'admin', 5)

user1.show_info()
admin.show_info()

users = User.count
admins = SuperUser.count
print(f'Всего обычных пользователей: {users}')
print(f'Всего супер-пользователей: {admins}')

print(user1 < user2)
print(admin > user3)
print(user1 == user3)

user3.name = 'Ringo Star'
user1.password = 'Pa$$w0rd'

print(user3.name)
print(user2.password)
print(user2.login)

print(user1.grade) 
user2.login = 'geo'

admin.grade = 10 