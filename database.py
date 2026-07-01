import sqlite3


class Database:

    def __init__(self):

        self.connection = sqlite3.connect("passwords.db")

        self.cursor = self.connection.cursor()

        self.create_tables()

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password_hash TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            website TEXT,
            email TEXT,
            password TEXT,
            owner INTEGER,
            FOREIGN KEY(owner) REFERENCES users(id)
        )
        """)

        self.connection.commit()

    def close(self):

        self.connection.close()