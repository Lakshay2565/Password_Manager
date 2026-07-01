from cryptography.fernet import Fernet
import os


class Encryption:

    def __init__(self):

        self.key_file = "secret.key"

        self.load_key()

        self.fernet = Fernet(self.key)

    # -----------------------------
    # Load or Create Key
    # -----------------------------
    def load_key(self):

        if os.path.exists(self.key_file):

            with open(self.key_file, "rb") as file:

                self.key = file.read()

        else:

            self.key = Fernet.generate_key()

            with open(self.key_file, "wb") as file:

                file.write(self.key)

    # -----------------------------
    # Encrypt Password
    # -----------------------------
    def encrypt(self, password):

        encrypted = self.fernet.encrypt(
            password.encode()
        )

        return encrypted.decode()

    # -----------------------------
    # Decrypt Password
    # -----------------------------
    def decrypt(self, encrypted_password):

        password = self.fernet.decrypt(
            encrypted_password.encode()
        )

        return password.decode()