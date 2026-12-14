import sqlite3

def delete_users_table(db_name: str):
    """Удаляет таблицу users из базы данных SQLite."""
    try:
        # Подключаемся к базе данных
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        # SQL-запрос для удаления таблицы
        cursor.execute("DROP TABLE IF EXISTS users;")
        print("Таблица 'users' успешно удалена.")

    except sqlite3.Error as e:
        print(f"Ошибка при удалении таблицы: {e}")

    finally:
        # Закрываем соединение с базой данных
        if conn:
            conn.close()

# Пример использования
delete_users_table('base.users')

