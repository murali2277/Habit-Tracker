from views.auth_view import AuthView
from utils.validators import read_number

class AuthController:
    def __init__(self, auth_service):
        self.auth_service = auth_service

    def show_menu(self):
        AuthView.display_guest_menu()
        choice = read_number()

        if choice == 1:
            self.register()
        elif choice == 2:
            self.login()
        elif choice == 0:
            print("\nbye!")
            exit()
        else:
            print("choose a correct menu")

    def register(self):
        print("\nRegister")
        username = input("Username: ").strip()
        email = input("Email: ").strip()
        password = input("Password: ").strip()

        if username == "" or email == "" or password == "":
            print("All fields are required")
            return

        success, msg = self.auth_service.register(username, email, password)
        print(msg)

    def login(self):
        print("\nLogin")
        username = input("Username: ").strip()
        password = input("Password: ").strip()

        success, msg = self.auth_service.login(username, password)
        print(msg)
