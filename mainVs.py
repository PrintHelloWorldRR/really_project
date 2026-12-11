import os
os.system('cls')


# begin
"""def check_password(password):
    if len(password)<8:
        raise ValueError("password should be more 8 symbols")
    elif " " in password:
        raise ValueError("password not should has space")
    elif not any(char.isdigit() for char in password):
            raise ValueError("password should has at least one digit")
    return "password was created!"
try:
    answer = check_password(input())
    print(answer)
except ValueError as er:
     print(F"{er}")"""""


"""my_list = [10,20,30];print(my_list)
index_user = input("input index element that you want take: ")
try:
    print(my_list[int(index_user)])
except IndexError:
    print("This index not exists")
except ValueError:
    print("index can't be letter")"""



"""def withdraw(balance,amount):
    if balance<amount:
        raise ValueError("amount more than balance")
    elif amount<=0:
        raise ValueError("amount for withdrawal should be more zero")
    else:
        return balance-amount

try:
    money_user = withdraw(int(input("input balance: ")),int(input("input amount for withdrawal: ")))
except ValueError as e:
    print(e)
else:
    print(f"all good, your remains {money_user}")
finally:
    print("thanks that use our ATM")"""



"""class Students:
    university = "ITMO"
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def show_info(self):
        print(f"Student study in {self.university}, he is {self.age} years old and his name {self.name}")

    @classmethod
    def change_university(cls,new_name):
        cls.university = new_name
        print(f"Unviversity changed to {new_name}")

    def check_adult(self):
        return self.age>=18
    
Students.change_university("MGY")
student1 = Students("Ivan",22)
student2 = Students("VIKA",17)
student1.show_info()
print(student1.check_adult())"""

"""class BankAccount:

    def __init__(self):
        self.__balance = 0
    def deposit(self,amount):
        if amount>0:
            self.__balance +=amount
            print(f"Your account was replenished by {amount},you have {self.__balance}")
    def get_balance(self):
        return self.__balance

client1 = BankAccount()
client1.deposit(100)
client1.deposit(200)
print(client1.get_balance())
print(client1._balance)"""


"""class Vector:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def __str__(self):
        print(f"Vector: {self.x} , {self.y}")
    def __eq__(self,other):
        if isinstance(other,Vector):
            return self.x==other.x and self.y == other.y
        return False
vector1 = Vector(10,2)
vector2 = Vector(2,10)
vector3 = Vector(10,2)
vector1.__str__()
print(Vector.__eq__(vector1,vector2))
print(Vector.__eq__(vector1,vector3))"""

"""class Book:
    def __init__(self,title,author,pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.is_read = False
    def read(self):
        self.is_read = True
    def info(self):
        return f"{self.title} - {self.author},{self.pages} pages, Read - {self.is_read}"
    def __str__(self):
        return self.info()
book1 = Book("War and peace","L.N.Tolstoy",320)
book2 = Book("Evgeniy Onegin","A.S.Pushkin",220)
book1.read()
print(book1)
print(book2.info())"""


"""class Shape:
    def area(self):
        raise NotImplementedError
    def perimeter(self):
        raise NotImplementedError
    def __str__(self):
        return f"is shape {self.__class__.__name__}, perimeter = {self.perimeter()},area = {self.area()}"
from math import pi
class Circle(Shape):
    def __init__(self,radius):
        if radius <=0:
            raise ValueError("Radius should be more zero")
        self.radius = radius      
    def area(self):
        return pi * (self.radius**2)
    def perimeter(self):
        return 2 * pi * self.radius
class Rectangle(Shape):
    def __init__(self,width,height):
        if width<=0 or height <=0:
            raise ValueError("widht and height should be more zero")
        self.width = width
        self.height = height
    def area(self):
        return self.height*self.width
    def perimeter(self):
        return 2 * (self.width + self.height)
shapes = [
    Circle(5),
    Rectangle(3, 4),
    Rectangle(10, 2),
]
for shape in shapes:
    print(shape)"""


"""class Vector2D:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def __add__(self,other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y )
    def __sub__(self,other):
        if not isinstance(other,Vector2D):
            return NotImplemented
        return Vector2D(self.x - other.x , self.y - other.y)
    def __mul__(self,number):
        if not isinstance(number, (int , float)):
            return NotImplemented
        return Vector2D(self.x * number,self.y * number)
    def __rmul__(self,number):
        return self * number
    def __eq__(self,other):
        if not isinstance(other,Vector2D):
            return NotImplemented
        return (self.x == other.x and self.y == other.y)
    def __abs__(self):
        return (self.x**2 + self.y**2)**0.5
    def __repr__(self):
        return f"Vector2D({self.x}, {self.y})"

v1 = Vector2D(1, 2)
v2 = Vector2D(3, 4)

print(v1 + v2)
print(v1 - v2)
print(v1 * 2)
print(2 * v1)
print(abs(v1))
print(v1 == Vector2D(1, 2))"""

"""class Money:
    def __init__(self,amount,currency):
        self.amount = amount
        self.currency = currency
    @property
    def currency(self):
        return self._currency
    @currency.setter
    def currency(self,currency_user):
        if not self.is_valid_currency(currency_user):
            raise ValueError("incorrect input! currecncy should have 3 uppercase letters")
        self._currency = currency_user
    @staticmethod
    def is_valid_currency(currency_user):
        return (isinstance(currency_user , str )) and (len(currency_user) == 3) and (currency_user.isupper())
    def __repr__(self):
        return f"Money({self.amount}, '{self.currency}')"
    def __str__(self):
        return f"{self.amount} {self.currency}"
    def __eq__(self,other):
        if not isinstance(other , Money):
            return NotImplemented
        return self.amount == other.amount and self.currency == other.currency
    def __add__(self,other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("This values different")
        return Money(self.amount + other.amount , self.currency)
    def __sub__(self,other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("This values different")
        return Money(self.amount - other.amount, self.currency)
    def __mul__(self,factor):
        if not isinstance(factor , (int,float)):
            return NotImplemented
        return Money(self.amount * factor , self.currency)
    def __len__(self):
        return len(str(int(abs(self.amount))))
    @classmethod
    def from_string(cls,amount_AND_currency_user):
        amount , currency = amount_AND_currency_user.split()
        return cls(float(amount) , currency )
    
m1 = Money(100, "RUB")
m2 = Money(50, "RUB")
m3 = Money(100, "USD")

print(repr(m1))          # Money(100, 'RUB')
print(str(m1))           # 100 RUB
print(m1 == Money(100, "RUB"))  # True
print(m1 == m3)          # False
print((m1 + m2))         # 150 RUB
print((m1 - m2))         # 50 RUB
print((m1 * 2))          # 200 RUB
print(len(Money(1234.5, "RUB")))  # 4

# 1. Проверка @property и @staticmethod
try:
    m = Money(100, "rub")  # маленькие буквы
except ValueError as e:
    print("Ошибка поймана:", e) # Ошибка поймана: Неверный формат валюты

# 2. Проверка @classmethod
m1 = Money.from_string("250 USD")
print(repr(m1)) # Money(250, 'USD') (или Money(250.0, 'USD'))
print(m1 + Money(50, "USD")) # 300 USD

m2 = Money(10, "EUR")
print(m1 == m2) # False
"""
"""from abc import abstractmethod, ABC 

class Employee(ABC):
    
    def __init__(self , name , base_salary):
        self.name = name
        self.base_salary = base_salary
    @abstractmethod
    def calculate_salary(self):
        pass
    def __str__(self):
        return f"Employee: {self.name}, Salary: {self.calculate_salary()}"

class Manager(Employee):
    def __init__(self, name , base_salary , bonus):
        super().__init__(name , base_salary)
        
        self.bonus = bonus
    def calculate_salary(self):
        return self.base_salary + self.bonus

class Developer(Employee):
    def __init__(self , name , base_salary , language):
        super().__init__(name , base_salary)
        self.language = language
    def calculate_salary(self):
        if self.language == "Python":
            return self.base_salary * 1.5
        return self.base_salary
try:
    ob1 = Employee("Ivan" , 50_000)
except TypeError as e:
    print(f"Error : {e}")
maneger1 = Manager("Petya", 70_000, 2_000)
developer1 = Developer("Misha", 100_000 , "Python")
developer2 = Developer("Sasha", 80_000 , "Java")

print(maneger1)
print(developer1)
print(developer2)
Employees = [maneger1 , developer1 , developer2]

total_salary = 0
for emp in Employees:
    print(emp)
    total_salary += emp.calculate_salary()
print(total_salary)"""

"""class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    def __str__(self):
        return f"Brand - {self.brand}"

class Car(Vehicle):
    def __init__(self , brand , wheels):
        super().__init__(brand)
        self.wheels = wheels
    def __str__(self):
        return f"{super().__str__()}, quantity wheels - {self.wheels}"

class ElectricCar(Car):
    def __init__(self, brand , wheels , battery_capacity):
        super().__init__(brand , wheels)
        self.battery_capacity = battery_capacity
    def __str__(self):
        return f"{super().__str__()}, battery capacity - {self.battery_capacity}"

car_1 = ElectricCar("Tesla", 4, 100)
print(car_1)"""

"""class LogMixin:
    def log(self , message):
        print(f"[LOG]: {message}")

class User:
    def __init__(self, name , email):
        self.name = name
        self.email = email

class AdminUser(User , LogMixin):
    def ban_user(self, target_user_name):
        self.log(f"User {target_user_name} was banned by {self.name}")

admin = AdminUser("Ivan", "ivan@mail.ru")
admin.ban_user("Petr")"""

"""from dataclasses import dataclass

@dataclass
class Product:
    name : str
    _price : float

    @property
    def price(self):
        return self._price
    @price.setter
    def price(self , value):
        if value < 0:
            raise ValueError("We can't change your balance , because amount should be more zero ")
        self._price = value

    @property
    def price_with_tax(self):
        return self._price * 1.2

# Проверка
p = Product("Ноутбук", 1000)
print(p) # Автоматически сгенерированный dataclass __repr__: Product(name='Ноутбук', _price=1000)
print(f"Цена с налогом: {p.price_with_tax}") # 1200.0

try:
    p.price = -50
except ValueError as e:
    print("Ошибка:", e)""" # Ошибка: Цена не может быть отрицательной!

"""from dataclasses import dataclass

@dataclass
class UserProfile:
    username : str
    _age : int
    @property
    def age(self):
        return self._age
    @age.setter
    def age(self , value ):
        if value < 0 or value > 150:
            raise ValueError("Unacceptable age!")
        self._age = value
    @property
    def is_adult(self):
        return self._age >= 18"""

"""from dataclasses import dataclass

@dataclass
class PlayerStats:
    name : str
    _health : int = 100
    _mana : int = 50

    @property
    def health(self):
        return self._health
    @health.setter
    def health(self , value):
        if value < 0 or value > 100:
            raise ValueError("Meaning should be greater than zero and less than 100")
        self._health = value

    @property
    def mana(self):
        return self._mana
    @mana.setter
    def mana(self , value):
        if value < 0 or value > 100:
            raise ValueError("Meaning should be greater than zero and less than 100")
        self._mana = value

    @property
    def is_alive(self):
        return self._health > 0

    def __post_init__(self):
        if self._health < 0 or self._health > 100:
            raise ValueError("Health should be between 0 and 100")
        if self._mana < 0 or self._mana > 100:
            raise ValueError("Mana hould be between 0 and 100")"""


"""class Duck:
    def quack(self):
        return f"kria-kria"

class Person:
    def quack(self):
        return f"I am a human , but i quacking!"
def make_it_quack(duck_like_object):
    print(duck_like_object.quack())

d = Duck()
p = Person()

make_it_quack(d) # Кря-кря!
make_it_quack(p)""" # Я человек, но крякаю!

"""class Car:
    __slots__ = ('brand', 'model')

    def __init__(self, brand , model):
        self.brand = brand
        self.model = model
    def __str__(self):
        return f"brand - {self.brand} , model - {self.model}"
    
my_car = Car("Toyota", "Camry")
print(my_car)
try:
    my_car.color = "red"
except Exception as e:
    print(f"Error : {e}")"""

"""class Playlist:
    def __init__(self):
        self._songs = []
    def add_song(self , song):
        self._songs.append(song)
    def __len__(self):
        return len(self._songs)
    def __getitem__(self, index):
        return self._songs[index]
    def __iter__(self):
        return iter(self._songs)

# --- Проверка ---
my_music = Playlist()
my_music.add_song("Bohemian Rhapsody")
my_music.add_song("Hotel California")
my_music.add_song("Stairway to Heaven")

# Проверка __len__
print(f"Всего песен: {len(my_music)}") # Выведет: 3

# Проверка __getitem__
print(f"Вторая песня: {my_music[1]}") # Выведет: Hotel California

# Проверка __iter__
print("Список воспроизведения:")
for song in my_music:
    print(f" - {song}")"""

"""with open("doc_python.txt" , "r" , encoding = "utf-8") as f:
    text = f.read()
    print(text)"""

"""class DatabaseConnection:
    def __init__(self , db_name):
        self.db_name = db_name
    def __enter__(self):
        print(f"[DB] connect to the {self.db_name}")
        return self
    def __exit__(self , exc_type , exc_value , traceback):
        if exc_type != None: 
            print(f"[DB] Error! transaction rollback.")
        print(f"[DB] disconnect from {self.db_name}")
        return False
#1 without errors
with DatabaseConnection("ShopDB") as db:
    pass

#2 with error
try:
    with DatabaseConnection("ShopDB") as ab:
        error = 10/0
except ZeroDivisionError as e:
    print(f"Error! - {e}")   

with open('dsds.txt' , 'w' , 'utf-8'):
    pass #23"""

"""with open("diary.txt" , mode = 'w' , encoding = 'utf-8') as f:
    f.write("day 1: Learned files\n")
    f.write("day 2: Learned JSON\n")
    f.write("day 3: Learned CSV\n")

with open("diary.txt" , mode = 'a' , encoding = 'utf-8') as f:
    f.write("day 4: Relaxing\n")

with open("diary.txt" , mode = 'r' , encoding = 'utf-8') as f:
    for line in f:
        print(line.strip())"""

"""import json
player = {
    'name' : "Ivan",
    'level' : 5,
    'inventory' : ['swoard' , 'shield']
}

with open('save.json' , 'w' , encoding = 'utf-8') as f:
    json.dump(player, f , indent = 2 , ensure_ascii = False)

print('game was saved')

with open('save.json' , 'r' , encoding = 'utf-8') as f:
    loaded_player = json.load(f)
    

print(f'level - {loaded_player['level']}')
print(f'inventory - {', '.join(loaded_player['inventory'])}')"""


"""import csv
product = [
    {'name' : 'Laptop' , 'price' : 50_000 , 'amount' : 10},
    {'name' : 'Gaming computer' , 'price' : 100_000 , 'amount' : 20},
    {'name' : 'Iphone' , 'price' : 150_000 , 'amount' : 5}
]

with open('warehouse.csv' ,'w' , newline = '',encoding = 'utf-8') as f:
    names_title = ['name' , 'price' , 'amount']
    file_for_csv = csv.DictWriter(f , fieldnames = names_title)
    file_for_csv.writeheader()
    file_for_csv.writerows(product)

with open('warehouse.csv' , 'r' , encoding = 'utf-8' ) as f:
    read_file = csv.DictReader(f)
    for row in read_file:
        print(f'product - {row['name']}  price on warehouse - {int(row['price']) * int(row['amount'])}')"""

"""def easy_gen():
    print('Step 1')
    yield 1

    print('Step 2')
    yield 2

    print('Step 3')
    yield 3

neg = easy_gen()

print(next(neg))
print(next(neg))"""

"""def countdown(n):
    while n > 0:
        yield n
        n -= 1
for number in countdown(4):
    print(number)"""

"""def read_file_lines(filepath):
    with open(filepath , 'r' , encoding = 'utf-8') as f:
        for line in f:
            yield line.strip()

try:
    for line in read_file_lines('diary.txt'):
        print(f'Read - {line}')
except Exception as e:
    print(e)"""

"""def fibonacci():
    a = 0
    b = 1
    while True:
        yield a
        a,b = b, a+b
amount_iteration = 0
for number in fibonacci():
    print(number , end = "---")
    amount_iteration += 1
    if amount_iteration >= 10:
        break"""
"""def number_generator(limit):
    n = 1
    while n != limit:
        yield n
        n += 1

def even_filter(numbers):
    for num in numbers:
        if num % 2 == 0:
            yield num

for num in even_filter(number_generator(10)):
    print(num , end = ', ')"""

"""def chunk_generator(data, chunk_size):
    for i in range(0, len(data) , chunk_size):
        yield data[i : i + chunk_size]

for chunk in chunk_generator([1,2,3,4,5] , 2):
    print(chunk , end = '  ')"""

"""def infinite_cycle(items):
    while True:
        for item in items:
            yield item

my_list = ['red' , 'green' , 'blue']
iteration = 0
for iteration , i in enumerate(infinite_cycle(my_list), start = 1):
    print(i , end = ' ' )
    if iteration == 7:
        break"""

"""import json
import random
from dataclasses import dataclass , asdict
@dataclass
class Player:
    name : str
    score : int
    def __str__(self):
        return f'name - {self.name} , score - {self.score} '

def generate_players(count):
    for i in range(count):
        player_name = f'PLAYER_{i + 1}'
        random_score = random.randint(1,100)
        player = Player(name = player_name, score = random_score)
        yield player

players_list = [ ]
for player in generate_players(5):
    print(player)
    players_list.append(player)

players_data = [asdict(player) for player in players_list]

with open('players.json' , 'w' , encoding = 'utf-8') as f:
    json.dump(players_data , f , ensure_ascii = False , indent = 2)
    print('Players were saved!')

with open('players.json' , 'r' , encoding = 'utf-8') as f:
    loaded_data = json.load(f)

for data in loaded_data:
    print(data['name'] , data['score'])"""

"""import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args,**kwargs)
        end = time.time()
        print(f'Execution time - {end - start:.4f}')
        return result
    return wrapper

@timer
def sum_from_1_to_100000():
    sum_num = 0
    for i in range(1,1_000_000+1):
        sum_num += i
    return sum_num

print(sum_from_1_to_100000())"""

"""import functools
def repeat(times):
    def my_decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return my_decorator

@repeat(3)
def yra():
    print("YRA!")
yra()"""

"""import functools

def debug(func):
    @functools.wraps(func)
    def wrapper(*args , **kwargs):
        print(f'Call function : {func.__name__ } with argumets : {args} , {kwargs}')
        result = func(*args, **kwargs)
        print(result)
        return result
    return wrapper
@debug
def add(a,b):
    return a + b
add(3,2)

print(f"Имя функции: {add.__name__}")"""

"""class InsufficientFundsError(Exception):
    def __init__(self, balance , amount):
        super().__init__(f'Not enough funds! Balace: {balance} , need: {amount}')
        self.balance = balance
        self.amount = amount

class BankAccount:
    def __init__(self , owner , balance):
        self.owner = owner
        self.balance = balance
    def withdraw(self , amount):
        if amount > self.balance:
            raise InsufficientFundsError(self.balance , amount)
        self.balance -= amount
        return f'Succesfully withdraw {amount}'

account = BankAccount("Ivan" , 100)
print(account.withdraw(50))

try:
    w = account.withdraw(200)
except InsufficientFundsError as e:
    print(e)"""

"""import sqlite3

conn = sqlite3.connect('school.db')
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY , name TEXT , age INTEGER)")
conn.commit()

def add_student(name, age):
    cursor.execute("INSERT INTO students (name, age) VALUES (? , ?)" , (name , age))
    conn.commit()

add_student("Иван", 20)
add_student("Мария", 21)
add_student("Алексей", 19)


cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()
for row in rows:
    print(row)"""

#cursor.execute("""
#   UPDATE students 
#   SET age = 21 
#    WHERE name = 'Иван'
#""")
#cursor.execute("DELETE FROM students WHERE id = 3")
#conn.commit()


#cursor.execute("SELECT * FROM students ORDER BY age DESC")
#cursor.execute("SELECT * FROM students ORDER BY age")
#cursor.execute("SELECT * FROM students ORDER BY age ASC LIMIT 2")
#cursor.execute("SELECT * FROM students WHERE city = 'Москва' AND age > 18")
#cursor.execute("SELECT COUNT(*) FROM students")
#cursor.execute("UPDATE * FROM students SET age = age + 1 WHERE city = 'Казань' ")
"""from dataclasses import dataclass
import sqlite3
@dataclass
class expense:
    category : str
    amount : float
    description : str

class ExpenseTracker:
    def __init__(self):
        self.conn = sqlite3.connect('finance.db')
        self.cursor = self.conn.cursor()
        self.cursor.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY , category TEXT , amount REAL , description TEXT)")
        self.conn.commit()

    def add_expense(self , expense: expense):
        self.cursor.execute("INSERT INTO expenses (category , amount , description) VALUES (? , ? , ?)" , (expense.category , expense.amount , expense.description))
        self.conn.commit()
    def close(self):
        self.conn.close()
    def get_stats(self):
        self.cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
        for row in self.cursor.fetchall():
            yield str(row[0]) , float(row[1])

tracker = ExpenseTracker()

tracker.add_expense(expense("Vehicle" , 500 , "Underground"))
tracker.add_expense(expense("Food" , 400 , "Burger_king"))
tracker.add_expense(expense("Vehicle" , 200 , "Underground"))

for i in tracker.get_stats():
    print(i)

tracker.close()"""

"""import sqlite3

from dataclasses import dataclass
class TaskNotFoundError(Exception):
    pass

@dataclass
class Task:
    title : str

class TaskManager:
    def __init__(self):
        self.conn = sqlite3.connect('todo.db')
        self.cursor = self.conn.cursor()
        self.cursor.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT , title TEXT , is_done NTEGER DEFAULT 0)")
        self.conn.commit()
    def add_task(self , task : Task):
        self.cursor.execute("INSERT INTO tasks (title) VALUES (?)" , (task.title,))
        self.conn.commit()
        print(f'Task {task.title} was added')
    def complete_task(self , task_id : int):
        self.cursor.execute("UPDATE tasks SET is_done = 1 WHERE id = ?" , (task_id,))
        if self.cursor.rowcount == 0:
            raise TaskNotFoundError(f'Task with id {task_id} not founded')
        self.conn.commit()
        print(f'Task with id {task_id} was completed')
    def get_pending_tasks(self):
        self.cursor.execute("SELECT id , title FROM tasks WHERE is_done = 0")
        for id,title in self.cursor.fetchall():
            yield id , title

manager = TaskManager()
manager.add_task(Task("Buy bread"))
manager.add_task(Task("Learn SQL"))
for row in manager.get_pending_tasks():
    print(row)
manager.complete_task(1)
for row in manager.get_pending_tasks():
    print(row)
try:
    manager.complete_task(99)
except TaskNotFoundError as e:
    print(e)"""

"""import sqlite3

conn = sqlite3.connect('movies.db')
cursor = conn.cursor()
"""
#cursor.execute("DROP TABLE IF EXISTS movies") # Очищаем старую таблицу, если есть
#cursor.execute("""
#    CREATE TABLE movies (
#        id INTEGER PRIMARY KEY,
#        title TEXT,
#        genre TEXT,
#        rating REAL,
#        release_year INTEGER
#    )
#""")
"""
# Данные для теста
movies = [
    ("Star Wars", "Sci-Fi", 8.6, 1977),
    ("Star Trek", "Sci-Fi", 8.4, 2009),
    ("The Godfather", "Drama", 9.2, 1972),
    ("Pulp Fiction", "Crime", 8.9, 1994),
    ("Inception", "Sci-Fi", 8.8, 2010),
    ("The Dark Knight", "Action", 9.0, 2008),
    ("Interstellar", "Sci-Fi", 8.7, 2014),
    ("Fight Club", "Drama", 8.8, 1999)
]

cursor.executemany("INSERT INTO movies (title, genre, rating, release_year) VALUES (?, ?, ?, ?)", movies)
conn.commit()
print("База данных фильмов создана!")
for row in cursor.execute("SELECT * FROM movies WHERE title LIKE '%Star%'"):
    print(f"Films where title has word Star - {row}")
for row in cursor.execute("SELECT * FROM movies WHERE rating BETWEEN 8.5 AND 9.0"):
    print(f'Films with rating 8.5-9 - {row}')
print(*cursor.execute("SELECT AVG(rating) AS avg_rating FROM movies").fetchall())
for row in cursor.execute("SELECT genre, MAX(rating) , MIN(rating) FROM movies GROUP BY genre"):
    print(row)
for row in cursor.execute("SELECT title, release_year FROM movies ORDER BY release_year DESC LIMIT 3"):
    print(row)"""


#import numpy as np
"""array_numpy = np.arange(1 , 11)
print(f'array - {array_numpy}')
print(f'shape - {array_numpy.shape}')
print(f'type - {array_numpy.dtype}')
print(f'size - {array_numpy.size}')
matrix = array_numpy.reshape(2,5)
print('matrix :')
print(matrix)

scores = np.array([45, 80, 55, 90, 70, 30, 100])
print(f'Scores - {scores}')
scores += 10
print(scores)
print(scores.mean())
passed = scores[scores >= 60]
print(f'Good scores - {passed}')

sales = np.array([
    [10, 20, 15],  # День 1
    [5,  15, 10],  # День 2
    [20, 30, 25]   # День 3
])
print(sales.sum())
print(sales.sum(axis = 1))
print(sales.sum(axis = 0))"""

"""matrix = np.arange(16).reshape(4,4)
print(f"Second column - {matrix[: , 1]}")
print(f"Third row - {matrix[2,:]}")
print("Middle square:")
print(matrix[1:3 , 1:3])"""

"""sales = np.array([
    [10, 20, 30, 40],  # Магазин 1
    [5,  15, 25, 35],  # Магазин 2
    [20, 10, 5,  50]   # Магазин 3
])
bonuses = np.array([100 , 200 , 300])
bonuses = bonuses.reshape(3,1)
print(bonuses)
print(f"Sum sales and bonuses = {sales + bonuses}")
print("-----------------------")
print(sales)
coeffs = np.array([0.9, 0.8, 0.95, 1.0])

print(sales * coeffs)"""

"""arr = np.arange(21)
print(arr[(arr >5) & (arr < 15)])
print(arr[ (arr < 3) | (arr > 18)])
print(arr[arr % 2 == 0])"""

"""monday = np.array([10, 20, 30])
tuesday = np.array([40, 50, 60])
arr = np.concatenate((monday , tuesday))
matrix = np.vstack((monday , tuesday))
print(matrix)
matrix = np.vstack((matrix , [70, 80, 90]))
print(matrix)"""

"""data = np.array([[1, 2, 3], [4, 5, 6]])
np.savetxt('my_data.csv', data , delimiter=";")
del(data)
data1 = np.loadtxt('my_data.csv' , delimiter=';')
print(data1)"""

"""A = np.array([[2, 1], [1, 3]])
B = np.array([10, 15])
X = np.linalg.solve(A,B)
print(X)"""

"""np.random.seed(100)
arr = np.random.randint(1 , 7 , size = 10)
print(len(arr[arr==6]))

names = np.array(["Alice", "Bob", "Charlie", "Diana", "Eve"])
scores = np.array([500, 800, 300, 950, 600])
print(names[np.argmax(scores)] , scores[np.argmax(scores)])
print(names[np.argsort(scores)[::-1]])

temps = np.array([22.5, 23.1, np.nan, 24.0, np.nan, 22.8])
print(temps.mean())
print(np.nanmean(temps))
print(np.nan_to_num(temps))"""

"""# Данные о продажах (4 магазина x 5 товаров). 
# Заполнены случайными числами, но есть пропуски (NaN).
np.random.seed(42)
sales = np.random.randint(10, 100, size=(4, 5)).astype(float)
sales[1, 2] = np.nan  # Сломался датчик во 2-м магазине, 3-й товар
sales[3, 0] = np.nan  # Сломался датчик в 4-м магазине, 1-й товар

# Цены на товары (5 штук)
prices = np.array([100, 250, 50, 300, 150])

clean_sales = np.nan_to_num(sales)
print(clean_sales.sum())
store_sales = clean_sales.sum(axis = 1)
print(store_sales)
print(clean_sales.sum(axis = 0))
print(np.argmax(store_sales) + 1)
#1 way, i tried to optimize the code , but i can't
""""""print("_______")
list_shop = []
for shop in clean_sales:
    print(shop)
    temp = sum(shop) 
    if temp> 200:
        list_shop.append(temp)
print(list_shop)
#2 way, it is more correct
print(store_sales[store_sales > 200])
print(clean_sales * prices)"""

"""import numpy as np

np.random.seed(2023) # Чтобы данные были одинаковыми

# 5 игроков, 4 матча. 
# Случайные очки от 10 до 50.
scores = np.random.randint(10, 50, size=(5, 4)).astype(float)

# Симулируем потерю данных (дисконнекты)
scores[0, 1] = np.nan  # Игрок 0 пропустил 2-й матч
scores[2, 3] = np.nan  # Игрок 2 пропустил 4-й матч

# Имена игроков
players = np.array(["Shadow", "Viper", "Ghost", "Reaper", "Frost"])

# Коэффициенты важности матчей (1-й - обычный, 4-й - финал)
weights = np.array([1.0, 1.2, 1.5, 2.0])

print("Очки игроков (с пропусками):\n", scores)
print("Имена:", players)"""

import pandas as pd
"""#1
students = {
    'name': ['Ivan' , 'Misha' , 'Vova'],
    'age': [25 , 20 , 32],
    'grade': [5 , 4 , 3]
}
df = pd.DataFrame(students)
print(df)
#2
df_new = pd.DataFrame(df)
df_new.index = ['student_1', 'student_2', 'student_3']
print(df_new)
#3
print(df_new.columns)
print(df_new.index)
print(df_new.values)
print(df_new.head(2))
print(df_new.tail(2))"""
#4


"""#6
#1
print(df['salary'])
print(df[['name', 'age']])
print(df[df['age'] > 25])
#2
print(df.loc[1])
print(df.loc[2,'salary'])
print(df.loc[:,'age'])
print(df.loc[0:1])
#3
print(df.iloc[2,0])
print(df.iloc[0,2])
print(df.iloc[0:2])
print(df.iloc[:,[0,2]])"""
"""employees = [
    ['Ivan' , 25 , 25000],
    ['Misha' , 20 , 40000],
    ['Vova' , 32 , 60000]
]

df = pd.DataFrame(employees , columns=['name' ,'age' , 'salary'])
print(df)

df['bonus'] = [5000, 3000, 7000]
df['salary_year'] = df['salary'] * 12
df['is_adult'] = df['age'] > 25
print(df)

del df['age']
df['test'] = 0
del df['test']
print(df)"""

"""data = {
    'name': ['Ivan', 'Misha', 'Vova', 'Alex'],
    'age': [25, None, 32, None],
    'salary': [25000, 40000, None, 35000]
}

df = pd.DataFrame(data)

print(df.isnull())
df = df.dropna(how="any")
print(df)
data = {
    'name': ['Ivan', 'Misha', 'Vova', 'Alex'],
    'age': [25, None, 32, None],
    'salary': [25000, 40000, None, 35000]
}

df = pd.DataFrame(data)
df = df.fillna(value=0)
print(df)
data = {
    'name': ['Ivan', 'Misha', 'Vova', 'Alex'],
    'age': [25, None, 32, None],
    'salary': [25000, 40000, None, 35000]
}

df = pd.DataFrame(data)
print(df)
df = df.fillna(value=df[['age','salary']].mean())
print(df)
#df.fillna(value=df.mean())
#print(df)"""
"""emps = pd.DataFrame({
    'name': ['Ivan', 'Misha', 'Vova'],
    'age': [25, 20, 32]
})
salary = pd.DataFrame({
    'salary': [25000, 40000, 60000]
})
result1 = emps.join(salary)
print(result1)
result2 = emps.join(salary , how = 'inner')
print(result2)
result3 = emps.join(salary , how = 'outer')
print(result3)
emps = pd.DataFrame({
    'name': ['Ivan', 'Misha', 'Vova'],
}, index=[0, 1, 2])

salary = pd.DataFrame({
    'salary': [25000, 40000, 60000]
}, index=[0, 1, 3])
print(emps.join(salary , how = 'left'))
print(emps.join(salary , how = 'right'))
print(emps.join(salary , how = 'inner'))
print(emps.join(salary , how = 'outer'))
employees = pd.DataFrame({
    'employee_id': [101, 102, 103],
    'name': ['Ivan', 'Misha', 'Vova']
})
salary = pd.DataFrame({
    'id': [101, 102, 103],
    'salary': [25000, 40000, 60000]
})
result1 = employees.merge(salary , left_on = 'employee_id' , right_on = 'id')
print(result1)
employees = pd.DataFrame({
    'employee_id': [101, 102],
    'name': ['Ivan', 'Misha']
})
orders = pd.DataFrame({
    'employee_id': [101, 101, 102, 101],
    'order': ['A', 'B', 'C', 'D']
})
result = employees.merge(orders , on = 'employee_id')
print(result)"""

"""orders = pd.DataFrame({
    'Empno': [1001, 1001, 1002, 1002, 1002, 1003],
    'Total': [100, 200, 150, 250, 300, 500]
})

orders_group = orders.groupby(["Empno"])
print(orders_group)
orders_group_mean = orders_group["Total"].mean()
print(orders_group_mean)
orders_group_sum = orders_group["Total"].sum()
print(orders_group_sum)
#4
print((150+250+300)/3)
print(orders.groupby(['Empno'])['Total'].mean())"""

"""semployees = {
    'name': ['Ivan', 'Misha', 'Vova', 'Alex'],
    'age': [25, 20, 32, 28],
    'salary': [25000, 40000, 60000, 35000]
}

df = pd.DataFrame(employees)
df.to_csv("employees.csv" , index=False)
df_new = pd.read_csv('employees.csv')
print(df_new)

df_new = pd.read_csv("employees.csv" , usecols=['name' , 'salary'])
print(df_new)
df_new = pd.read_csv("employees.csv" , nrows=2)
print(df_new)
df.to_excel('employees.xlsx' , index=False)"""
"""import matplotlib.pyplot as plt
data = {
    'Date': [
        '2025-09-01',
        '2025-09-02',
        '2025-09-03',
        '2025-09-04',
        '2025-09-05',
        '2025-09-06'
    ],
    'Sales': [100, 150, 200, 120, 180, 240]
}

df = pd.DataFrame(data)
#1
df["Date"] = pd.to_datetime(df['Date'])
print(df.info())
#2

df = df.set_index("Date")
print(df)
df.plot()
plt.show()
#4
infFor3Days = df.resample("3D").mean()
print(infFor3Days)
#5
print( (100 + 150 + 200) / 3 , (120 + 180 + 240) / 3)"""

import matplotlib.pyplot as plt

"""days = [1, 2, 3, 4, 5]
sales = [100, 150, 120, 200, 180]
expenses = [50, 70, 60, 90, 80]"""

"""plt.pie(sales , labels=days , autopct="%1.1f%%")
plt.title("Продажи магазина")
plt.xlabel("Days")
plt.ylabel("Sales")
plt.grid()
plt.legend()
plt.show()"""

"""fig, ax = plt.subplots(1, 2)
ax[0].plot(days, sales)
ax[1].plot(days , expenses)
plt.show()"""
import seaborn as sns
import plotly.express as px
days = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']
sales = [100, 150, 120, 200, 180, 250, 300]
expenses = [50, 70, 60, 90, 80, 120, 150]
plt.bar(days , sales)
plt.title("Sales for week")
plt.xlabel("Days")
plt.ylabel("Sales")
plt.grid()
plt.show()

sns.lineplot(x=days,y=expenses)
plt.title("Days and expenses")
plt.show()

fig = px.line(x = days , y = sales ,labels ={"x": "Дни", "y": "Продажи"},\
                title = "Interactive chart sales")

fig.show()