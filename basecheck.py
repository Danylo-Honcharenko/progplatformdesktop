import sqlite3
import ast


def show_users():
    db_user = sqlite3.connect('parts/tests.module1')
    cur = db_user.cursor()

    # Выполняем запрос для получения всех пользователей
    cur.execute('SELECT * FROM tests')

    # Получаем названия колонок
    column_names = [description[0] for description in cur.description]

    # Получаем все строки
    rows = cur.fetchall()

    # Выводим строки в формате "название колонки = значение"
    for row in rows:
        for column_name, value in zip(column_names, row):
            print(f"{column_name} = {value}")
        print("-" * 50)  # Разделитель для удобства чтения

    db_user.commit()
    db_user.close()


def get_info(name,column):
    db_user = sqlite3.connect('base.users')
    cur = db_user.cursor()

    cur.execute(f'SELECT {column} FROM users WHERE nickname = ?',(name,))
    result = cur.fetchone()
    a = result[0]
    aa = ast.literal_eval(a)
    print(aa)
    print(column)
    db_user.commit()
    db_user.close()


def change_info(name, column, value):
    db_user = sqlite3.connect('base.users')
    cur = db_user.cursor()
    cur.execute(f'UPDATE users SET {column} = ? WHERE nickname= ?',(value,name))
    db_user.commit()
    db_user.close()


def delete_user(name):
    db_user = sqlite3.connect('base.users')
    cur = db_user.cursor()
    cur.execute('DELETE FROM users WHERE nickname= ?',(name,))
    db_user.commit()
    db_user.close()


show_users()


