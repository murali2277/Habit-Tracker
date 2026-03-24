from controllers.user_controller import UserController
from controllers.auth_controller import AuthController
from services.auth_service import AuthService

def main():
    print("HEALTHY HABIT TRACKER")
    auth_service = AuthService()
    user_controller = UserController(auth_service)
    auth_controller = AuthController(auth_service)
    
    while True:
        if auth_service.current_user is None:
            auth_controller.show_menu()
        else:
            user_controller.show_menu()

if __name__ == "__main__":
    main()
