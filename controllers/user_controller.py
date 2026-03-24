from views.user_view import UserView
from models.user import Habit
from utils.validators import read_number
from controllers.friendship_controller import FriendshipController

class UserController:
    def __init__(self, auth_service):
        self.auth_service = auth_service
        self.friendship_controller = FriendshipController(auth_service)

    def show_menu(self):
        UserView.display_user_menu(self.auth_service.current_user.username)
        choice = read_number()

        if choice == 1:
            self.add_habit()
        elif choice == 2:
            self.view_habits()
        elif choice == 3:
            self.mark_habit_done()
        elif choice == 4:
            self.delete_habit()
        elif choice == 5:
            self.friendship_controller.add_friend()
        elif choice == 6:
            self.friendship_controller.view_friends()
        elif choice == 7:
            self.delete_user()
        elif choice == 8:
            print("Create post")
        elif choice == 9:
            self.auth_service.logout()
        elif choice == 0:
            print("\nbye!")
            exit()
        else:
            print("choose a valid menu")

    def add_habit(self):
        habit_name = input("Habit name: ").strip()
        print("Choose frequency: Daily, Weekly, Monthly")
        frequency = input("Frequency: ").strip().capitalize()

        if habit_name == "":
            print("Habit name is required.")
            return

        if frequency not in Habit.allowed_frequencies:
            print("Frequency must be Daily, Weekly, or Monthly")
            return

        habit = Habit(self.auth_service.current_user._user_id, habit_name, frequency)
        self.auth_service.current_user.habits[habit._habit_id] = habit
        # self.auth_service.save_data()
        print(f"Habit '{habit_name}' added with ID {habit._habit_id}.")

    def view_habits(self):
        UserView.display_habits(self.auth_service.current_user)

    def mark_habit_done(self):
        UserView.display_habits(self.auth_service.current_user)
        habit_id = read_number("Enter habit ID to mark complete: ")
        
        if habit_id in self.auth_service.current_user.habits:
            self.auth_service.current_user.habits[habit_id].mark_complete()
            # self.auth_service.save_data()
            print("Habit marked complete.")
        else:
            print(f"Habit ID {habit_id} not found")

    def delete_habit(self):
        UserView.display_habits(self.auth_service.current_user)
        habit_id = read_number("Enter habit ID to delete: ")
        
        if habit_id in self.auth_service.current_user.habits:
            removed = self.auth_service.current_user.habits.pop(habit_id)
            # self.auth_service.save_data()
            print(f"Habit '{removed.habit_name}' deleted.")
        else:
            print(f"Habit ID {habit_id} not found")

    def delete_user(self):
        if self.auth_service.delete_current_user():
            print("User deleted Successfully")
