from tracker import User


def print_banner():
    print("\n" + "=" * 50)
    print("       HEALTHY HABIT TRACKER")
    print("=" * 50)


def print_menu_guest():
    #print("\n--- Guest Menu ---")
    print("1. Register")
    print("2. Login")
    print("0. Exit")


def print_menu_logged_in(username):
    print(f"\n--- {username}'s Dashboard ---")
    print("1.  Add Habit")
    print("2.  View Habits")
    print("3.  Mark Habit Complete")
    print("4.  Delete Habit")
    print("5.  View Habit Logs")
    print("6.  View Habit Stats")
    print("7.  Add Friend")
    print("8.  View Friends")
    print("9.  Logout")
    print("0.  Exit")


def get_choice(prompt=">> "):
    try:
        return int(input(prompt))
    except ValueError:
        return -1


class HabitTrackerApp:

    def __init__(self):
        self.all_users = {}
        self.current_user = None

    def register(self):
        print("\n--- Register ---")
        username = input("Username : ").strip()
        email    = input("Email    : ").strip()
        password = input("Password : ").strip()

        if not username or not email or not password:
            print("All fields are required.")
            return

        try:
            user = User(username, email, password)
            self.all_users[username] = user
        except ValueError as e:
            print(e)

    def login(self):
        print("\n--- Login ---")
        username = input("Username : ").strip()
        password = input("Password : ").strip()

        if username not in self.all_users:
            print("User not found. Please register first.")
            return

        user = self.all_users[username]
        if user.login(password):
            self.current_user = user

    def add_habit(self):
        name = input("Habit name : ").strip()
        print("Frequency options: Daily, Weekly, Monthly")
        freq = input("Frequency  : ").strip().capitalize()

        try:
            self.current_user.add_habit(name, freq)
        except (ValueError, PermissionError) as e:
            print(e)

    def view_habits(self):
        try:
            self.current_user.display_habits()
        except PermissionError as e:
            print(e)

    def mark_complete(self):
        self.current_user.display_habits()
        habit_id = get_choice("Enter Habit ID to mark complete: ")
        notes = input("Notes (optional): ").strip()

        try:
            self.current_user.mark_habit_complete(habit_id, notes)
        except PermissionError as e:
            print(e)

    def delete_habit(self):
        self.current_user.display_habits()
        habit_id = get_choice("Enter Habit ID to delete: ")

        try:
            self.current_user.delete_habit(habit_id)
        except PermissionError as e:
            print(e)

    def view_logs(self):
        self.current_user.display_habits()
        habit_id = get_choice("Enter Habit ID to view logs: ")

        try:
            self.current_user.view_habit_logs(habit_id)
        except PermissionError as e:
            print(e)

    def view_stats(self):
        self.current_user.display_habits()
        habit_id = get_choice("Enter Habit ID for stats: ")

        if habit_id not in self.current_user.habits:
            print(f"No habit with ID {habit_id}.")
            return

        habit = self.current_user.habits[habit_id]
        print(f"\n--- Stats for '{habit.habit_name}' ---")
        print(f"  Completion rate : {habit.get_completion_rate()}%")
        print(f"  Current streak  : {habit.get_current_streak()} day(s)")
        print(f"  Total logs      : {len(habit.logs)}")
        print()

    def add_friend(self):
        print("\nRegistered users:")
        for uname in self.all_users:
            if uname != self.current_user.username:
                print(f"  - {uname}")

        friend_name = input("Enter username to add as friend: ").strip()

        if friend_name not in self.all_users:
            print("User not found.")
            return

        friend = self.all_users[friend_name]
        try:
            self.current_user.send_friend_request(friend)
        except PermissionError as e:
            print(e)

    def view_friends(self):
        try:
            self.current_user.display_friends()
        except PermissionError as e:
            print(e)

    def logout(self):
        self.current_user.logout()
        self.current_user = None

    def run(self):
        print_banner()

        while True:
            if self.current_user is None:
                print_menu_guest()
                choice = get_choice()

                if choice == 1:
                    self.register()
                elif choice == 2:
                    self.login()
                elif choice == 0:
                    print("\nGoodbye! Stay consistent with your habits!")
                    break
                else:
                    print("Invalid option.")
            else:
                print_menu_logged_in(self.current_user.username)
                choice = get_choice()

                if choice == 1:
                    self.add_habit()
                elif choice == 2:
                    self.view_habits()
                elif choice == 3:
                    self.mark_complete()
                elif choice == 4:
                    self.delete_habit()
                elif choice == 5:
                    self.view_logs()
                elif choice == 6:
                    self.view_stats()
                elif choice == 7:
                    self.add_friend()
                elif choice == 8:
                    self.view_friends()
                elif choice == 9:
                    self.logout()
                elif choice == 0:
                    print("\nGoodbye! Stay consistent with your habits!")
                    break
                else:
                    print("Invalid option.")


if __name__ == "__main__":
    app = HabitTrackerApp()
    app.run()