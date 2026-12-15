import sqlite3
from contextlib import closing
from typing import Optional


class UserRepository:
    """Доступ к таблице users."""

    def __init__(self, db_path: str = 'base.users'):
        self.db_path = db_path

    def _connect(self) -> sqlite3.Connection:
        db = sqlite3.connect(self.db_path)
        db.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            nickname TEXT,
            password TEXT,
            module1_progress TEXT DEFAULT '[1,0,0,0]',
            module2_progress TEXT DEFAULT '[1,0,0,0]',
            module3_progress TEXT DEFAULT '[1,0,0,0]',
            frames TEXT DEFAULT '[1,0,0]',
            background TEXT DEFAULT '[1,0,0]'
        )""")
        return db

    def find(self, nickname: str, password: str) -> Optional[str]:
        """Возвращает имя пользователя, если пара имя/пароль верна, иначе None."""
        with closing(self._connect()) as db:
            row = db.execute(
                'SELECT nickname FROM users WHERE nickname = ? AND password = ?',
                (nickname, password),
            ).fetchone()
        return row[0] if row else None

    def add(self, nickname: str, password: str) -> None:
        with closing(self._connect()) as db:
            db.execute('INSERT INTO users (nickname, password) VALUES (?, ?)',
                       (nickname, password))
            db.commit()
