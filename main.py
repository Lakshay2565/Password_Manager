from auth import Auth
from password_manager import PasswordManager


def password_menu(manager):

    while True:

        print("\n========== PASSWORD MANAGER ==========")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Search Website")
        print("4. Update Password")
        print("5. Delete Password")
        print("6. Generate Password")
        print("7. Logout")
        print("======================================")

        choice = input("\nEnter Choice: ")

        if choice == "1":

            manager.add_password()

        elif choice == "2":

            manager.view_passwords()

        elif choice == "3":

            manager.search_password()

        elif choice == "4":

            manager.update_password()

        elif choice == "5":

            manager.delete_password()

        elif choice == "6":

            manager.generate_password()

        elif choice == "7":

            manager.close()

            print("\nLogged Out Successfully.\n")

            break

        else:

            print("\nInvalid Choice.\n")


def main():

    auth = Auth()

    while True:

        print("\n========== WELCOME ==========")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        print("=============================")

        choice = input("\nEnter Choice: ")

        if choice == "1":

            auth.register()

        elif choice == "2":

            user_id = auth.login()

            if user_id is not None:

                manager = PasswordManager(user_id)

                password_menu(manager)

        elif choice == "3":

            auth.db.close()

            print("\nThank You!\n")

            break

        else:

            print("\nInvalid Choice.\n")


if __name__ == "__main__":
    main()