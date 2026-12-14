import random
import flet as ft
import sqlite3


class TestManager:
    def __init__(self, database: str = "tests.module1", task: str=None, ans1: str=None, ans2: str=None, ans3: str=None, cans: str=None, used_id: list = None):
        self.database = database
        self.task = task
        self.ans1 = ans1
        self.ans2 = ans2
        self.ans3 = ans3
        self.cans = cans
        self.used_id = used_id

    def create_test(self):
        db_test = sqlite3.connect(self.database)
        cur = db_test.cursor()
        cur.execute(f"""CREATE TABLE IF NOT EXISTS tests(
        id INTEGER PRIMARY KEY,
        task TEXT,
        answer1 TEXT,
        answer2 TEXT,
        answer3 TEXT,
        correct_answer TEXT
)""")
        cur.execute(
            f'INSERT INTO tests (task, answer1, answer2, answer3, correct_answer) VALUES (?,?,?,?,?)',
            (self.task, self.ans1, self.ans2, self.ans3, self.cans))
        db_test.commit()
        db_test.close()


    def get_task(self):
        db_test = sqlite3.connect(self.database)
        cur = db_test.cursor()
        cur.execute("SELECT * FROM tests ")
        rows = cur.fetchall()
        all_id = [x for x in range(1,len(rows))]
        free_id = list(filter(lambda x: x not in self.used_id, all_id))
        final_id = random.choice(free_id)
        data_dict = {item[0]: item for item in rows}
        db_test.commit()
        db_test.close()
        return data_dict.get(final_id), final_id




if __name__ == '__main__':
    task = 'Який тип даних буде у змінної x, якщо присвоїти їй значення "False?"'
    ans1 = "float"
    ans2 = "bool"
    ans3 = 'str'
    cans = ans3
    used_id=[]
    for i in range(6):
        result = TestManager(used_id=used_id).get_task()
        print(result[0], result[1])
        used_id.append(result[1])
