from database import Database
from encryption import Encryption
from password_generator import PasswordGenerator

class PasswordManager:

    def __init__(self, user_id):
        self.generator = PasswordGenerator()
        self.user_id = user_id
        self.db = Database()
        self.encryption = Encryption()

    # -------------------------
    # Add Password
    # -------------------------

    def add_password(self):

        print("\n===== Add Password =====\n")

        website = input("Website: ")
        email = input("Email/Username: ")
        password = input("Password: ")

        encrypted = self.encryption.encrypt(password)

        self.db.cursor.execute(
            """
            INSERT INTO passwords
            (website,email,password,owner)
            VALUES(?,?,?,?)
            """,
            (
                website,
                email,
                encrypted,
                self.user_id
            )
        )

        self.db.connection.commit()

        print("\nPassword Saved Successfully!\n")

    # -------------------------
    # View Passwords
    # -------------------------

    def view_passwords(self):

        self.db.cursor.execute(
            """
            SELECT id,website,email,password
            FROM passwords
            WHERE owner=?
            ORDER BY website
            """,
            (self.user_id,)
        )

        passwords = self.db.cursor.fetchall()

        if len(passwords) == 0:

            print("\nNo Passwords Saved.\n")
            return

        print()

        print("-" * 85)

        print(
            f"{'ID':<5}"
            f"{'Website':<25}"
            f"{'Email':<30}"
            f"{'Password'}"
        )

        print("-" * 85)

        for row in passwords:

            decrypted = self.encryption.decrypt(row[3])

            print(
                f"{row[0]:<5}"
                f"{row[1]:<25}"
                f"{row[2]:<30}"
                f"{decrypted}"
            )

    # -------------------------
    # Search Website
    # -------------------------

    def search_password(self):

        website = input("\nWebsite: ")

        self.db.cursor.execute(
            """
            SELECT id,website,email,password
            FROM passwords
            WHERE owner=?
            AND LOWER(website)=LOWER(?)
            """,
            (
                self.user_id,
                website
            )
        )

        result = self.db.cursor.fetchall()

        if len(result) == 0:

            print("\nNo Password Found.\n")
            return

        print()

        for row in result:

            print("----------------------------")

            print("ID :", row[0])

            print("Website :", row[1])

            print("Email :", row[2])

            print(
                "Password :",
                self.encryption.decrypt(row[3])
            )

            print("----------------------------")
    # -------------------------
    # Update Password
    # -------------------------

    def update_password(self):

        password_id = input("\nPassword ID: ")

        self.db.cursor.execute(
            """
            SELECT website,email,password
            FROM passwords
            WHERE id=?
            AND owner=?
            """,
            (
                password_id,
                self.user_id
            )
        )

        data = self.db.cursor.fetchone()

        if data is None:

            print("\nPassword Not Found.\n")
            return

        website = input(f"Website ({data[0]}): ")
        email = input(f"Email ({data[1]}): ")
        password = input("New Password: ")

        if website == "":
            website = data[0]

        if email == "":
            email = data[1]

        if password == "":
            encrypted = data[2]

        else:
            encrypted = self.encryption.encrypt(password)

        self.db.cursor.execute(
            """
            UPDATE passwords
            SET website=?,
                email=?,
                password=?
            WHERE id=?
            """,
            (
                website,
                email,
                encrypted,
                password_id
            )
        )

        self.db.connection.commit()

        print("\nPassword Updated.\n")

    # -------------------------
    # Delete Password
    # -------------------------

    def delete_password(self):

        password_id = input("\nPassword ID: ")

        self.db.cursor.execute(
            """
            DELETE FROM passwords
            WHERE id=?
            AND owner=?
            """,
            (
                password_id,
                self.user_id
            )
        )

        self.db.connection.commit()

        print("\nPassword Deleted.\n")

    # -------------------------
    # Close Database
    # -------------------------

    def close(self):

        self.db.close()
    # -------------------------
    # Generate Password
    # -------------------------

    def generate_password(self):

        print("\nGenerate Password\n")

        try:

            length = int(
                input("Length (default 16): ") or 16
            )

        except:

            length = 16

        if length < 8:
            length = 8

        password = self.generator.generate(length)

        print("\nGenerated Password:\n")

        print(password)

        print()