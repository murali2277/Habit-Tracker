from tracker import User


def show_title():
    print("HEALTHY HABIT TRACKER")


def show_guest_menu():
    print("\nGuest Menu")
    print("1. Register")
    print("2. Login")
    print("0. Exit")


def show_user_menu(username):
    print(f"\n{username}'s Menu")
    print("1. Add Habit")
    print("2. View Habits")
    print("3. Mark Habit Complete")
    print("4. Delete Habit")
    print("5. Add Friend")
    print("6. View Friends")
    print("7. Delete Friend")
    print("8. Logout")
    print("0. Exit")


def read_number(prompt=">> "):
    user_input = input(prompt).strip()
    if user_input.isdigit():
        return int(user_input)
    return -1


class HabitTrackerApp:
    def __init__(self):
        self.all_users = {}
        self.current_user = None

    def register_user(self):
        print("\nRegister")
        username = input("Username: ").strip()
        email = input("Email: ").strip()
        password = input("Password: ").strip()

        if username == "" or email == "" or password == "":
            print("All fields are required.")
            return

        if username in User.used_usernames:
            print("Username already exists.")
            return

        if email in User.used_emails:
            print("Email already registered.")
            return

        new_user = User(username, email, password)
        self.all_users[username] = new_user

    def login_user(self):
        print("\nLogin")
        username = input("Username: ").strip()
        password = input("Password: ").strip()

        if username not in self.all_users:
            print("User not found. Please register first.")
            return

        selected_user = self.all_users[username]
        if selected_user.login(password):
            self.current_user = selected_user

    def add_habit(self):
        habit_name = input("Habit name: ").strip()
        print("Choose frequency: Daily, Weekly, Monthly")
        frequency = input("Frequency: ").strip().capitalize()

        if not self.current_user.is_logged_in:
            print("Please login first.")
            return

        if habit_name == "":
            print("Habit name is required.")
            return

        if frequency not in ("Daily", "Weekly", "Monthly"):
            print("Frequency must be Daily, Weekly, or Monthly.")
            return

        self.current_user.add_habit(habit_name, frequency)

    def view_habits(self):
        if not self.current_user.is_logged_in:
            print("Please login first.")
            return
        self.current_user.display_habits()

    def mark_habit_done(self):
        if not self.current_user.is_logged_in:
            print("Please login first.")
            return

        self.current_user.display_habits()
        habit_id = read_number("Enter habit ID to mark complete: ")
        notes = input("Notes (optional): ").strip()
        self.current_user.mark_habit_complete(habit_id, notes)

    def delete_habit(self):
        if not self.current_user.is_logged_in:
            print("Please login first.")
            return

        self.current_user.display_habits()
        habit_id = read_number("Enter habit ID to delete: ")
        self.current_user.delete_habit(habit_id)

    def add_friend(self):
        if not self.current_user.is_logged_in:
            print("Please login first.")
            return

        print("\nUsers you can add")
        for username in self.all_users:
            if username != self.current_user.username:
                print(f"{username}")

        friend_name = input("Enter username to add: ").strip()
        if friend_name not in self.all_users:
            print("User not found.")
            return

        friend = self.all_users[friend_name]
        self.current_user.send_friend_request(friend)

    def view_friends(self):
        if not self.current_user.is_logged_in:
            print("Please login first.")
            return
        self.current_user.display_friends()

    def logout_user(self):
        self.current_user.logout()
        self.current_user = None

    def run(self):
        show_title()

        while True:
            if self.current_user is None:
                show_guest_menu()
                choice = read_number()

                if choice == 1:
                    self.register_user()
                elif choice == 2:
                    self.login_user()
                elif choice == 0:
                    print("\nGoodbye!")
                    break
                else:
                    print("Please choose a valid menu")
            else:
                show_user_menu(self.current_user.username)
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
                    self.add_friend()
                elif choice == 6:
                    self.view_friends()
                elif choice == 7:
                    self.logout_user()
                elif choice == 0:
                    print("\nGoodbye!")
                    break
                else:
                    print("Please choose a valid menu")


if __name__ == "__main__":
    app = HabitTrackerApp()
    app.run()
