import secrets
import string


class PasswordGenerator:

    def __init__(self):
        self.letters = string.ascii_letters
        self.numbers = string.digits
        self.symbols = "!@#$%^&*()-_=+?"

    def generate(self, length=16):

        characters = (
            self.letters +
            self.numbers +
            self.symbols
        )

        while True:

            password = "".join(
                secrets.choice(characters)
                for _ in range(length)
            )

            if (
                any(c.islower() for c in password)
                and any(c.isupper() for c in password)
                and any(c.isdigit() for c in password)
                and any(c in self.symbols for c in password)
            ):
                return password