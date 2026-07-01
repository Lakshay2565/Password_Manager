import hashlib

from database import Database


class Auth:

    def __init__(self):

        self.db = Database()

    # -----------------------------
    # Hash Password
    # -----------------------------
    def hash_password(self, password):

        return hashlib.sha256(
            password.encode()
        ).hexdigest()

    # -----------------------------
    # Register User
    # -----------------------------
    def register(self):

        print("\n===== Register =====\n")

        username = input("Username: ")

        password = input("Password: ")

        password_hash = self.hash_password(password)

        try:

            self.db.cursor.execute(
                """
                INSERT INTO users
                (username, password_hash)
                VALUES (?, ?)
                """,
                (username, password_hash)
            )

            self.db.connection.commit()

            print("\nRegistration Successful!\n")

        except:

            print("\nUsername already exists.\n")

    # -----------------------------
    # Login
    # -----------------------------
    def login(self):

        print("\n===== Login =====\n")

        username = input("Username: ")

        password = input("Password: ")

        password_hash = self.hash_password(password)

        self.db.cursor.execute(
            """
            SELECT id
            FROM users
            WHERE username=?
            AND password_hash=?
            """,
            (username, password_hash)
        )

        user = self.db.cursor.fetchone()

        if user:

            print("\nLogin Successful!\n")

            return user[0]

        print("\nInvalid Username or Password.\n")

        return None