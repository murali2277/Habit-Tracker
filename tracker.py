from datetime import date, datetime


class User:
    _next_user_id = 1
    used_emails = set()
    used_usernames = set()

    def __init__(self, username, email, password):
        if username in User.used_usernames:
            print("Username already exists.")
            return
        if email in User.used_emails:
            print("Email already registered.")
            return

        self._user_id = User._next_user_id
        User._next_user_id += 1

        self.username = username
        self.email = email
        self._password = self._encrypt_password(password)
        self.is_logged_in = False

        self.habits = {}
        self.friendships = []

        User.used_usernames.add(username)
        User.used_emails.add(email)

        print(f"User '{username}' registered successfully.")

    def _encrypt_password(self, password):
        encrypted = ""
        for ch in password:
            encrypted += chr(ord(ch) + 3)
        return encrypted

    def _check_password(self, password):
        return self._password == self._encrypt_password(password)

    def _must_be_logged_in(self):
        if not self.is_logged_in:
            print("Please login first")
            return

    def login(self, password):
        if self.is_logged_in:
            print("You are already logged in.")
            return True

        if self._check_password(password):
            self.is_logged_in = True
            print(f"Welcome, {self.username}!")
            return True

        print("Wrong password.")
        return False

    def logout(self):
        if not self.is_logged_in:
            print("You are not logged in.")
            return
        self.is_logged_in = False
        print("Logged out.")

    def add_habit(self, habit_name, frequency):
        self._must_be_logged_in()
        new_habit = Habit(self._user_id, habit_name, frequency)
        self.habits[new_habit._habit_id] = new_habit
        print(f"Habit '{habit_name}' added with ID {new_habit._habit_id}.")
        return new_habit

    def delete_habit(self, habit_id):
        self._must_be_logged_in()
        if habit_id not in self.habits:
            print(f"Habit ID {habit_id} not found.")
            return

        removed_habit = self.habits.pop(habit_id)
        print(f"Habit '{removed_habit.habit_name}' deleted.")

    def display_habits(self):
        self._must_be_logged_in()
        if len(self.habits) == 0:
            print("You have no habits yet.")
            return

        print("\nYour Habits")
        header = (
            f"{'ID':<5} {'Habit':<20} {'Freq':<10} "
            f"{'Status':<10} {'Created'}"
        )
        print(header)

        for habit in self.habits.values():
            status = "Done" if habit.completion_status else "Pending"
            created = habit.created_at.strftime("%Y-%m-%d %H:%M")
            row = (
                f"{habit._habit_id:<5} "
                f"{habit.habit_name:<20} "
                f"{habit.frequency:<10} "
                f"{status:<10} "
                f"{created}"
            )
            print(row)
        print()

    def mark_habit_complete(self, habit_id, notes=""):
        self._must_be_logged_in()
        if habit_id not in self.habits:
            print(f"Habit ID {habit_id} not found.")
            return

        habit = self.habits[habit_id]
        habit.mark_complete()

    def send_friend_request(self, other_user):
        self._must_be_logged_in()

        if not isinstance(other_user, User):
            print("Invalid user.")
            return

        if other_user._user_id == self._user_id:
            print("You cannot add yourself.")
            return

        for friendship in self.friendships:
            if friendship.involves(self._user_id, other_user._user_id):
                print(f"You are already friends with '{other_user.username}'.")
                return

        new_friendship = Friendship(self, other_user)
        self.friendships.append(new_friendship)
        other_user.friendships.append(new_friendship)
        print(f"You are now friends with '{other_user.username}'.")

    def display_friends(self):
        self._must_be_logged_in()
        if len(self.friendships) == 0:
            print("You have no friends")
            return

        print(f"\n{self.username}'s Friends")
        for friendship in self.friendships:
            friend = friendship.get_friend(self._user_id)
            since = friendship.since.strftime("%Y-%m-%d")
            print(f"{friend.username} {since}")
        print()


class Habit:
    _next_habit_id = 1
    allowed_frequencies = ("Daily", "Weekly", "Monthly")

    def __init__(self, user_id, habit_name, frequency):
        if frequency not in Habit.allowed_frequencies:
            print("Frequency must be Daily, Weekly, or Monthly.")
            return

        self._habit_id = Habit._next_habit_id
        Habit._next_habit_id += 1

        self._user_id = user_id
        self.habit_name = habit_name
        self.frequency = frequency
        self.completion_status = False
        self.created_at = datetime.now()
        self.logs = []

    def mark_complete(self):
        self.completion_status = True

class Friendship:
    _next_friendship_id = 1

    def __init__(self, user1, user2):
        self._friendship_id = Friendship._next_friendship_id
        Friendship._next_friendship_id += 1

        self.user1 = user1
        self.user2 = user2
        self.since = datetime.now()

    def involves(self, user_id_1, user_id_2):
        return {self.user1._user_id, self.user2._user_id}

    def get_friend(self, my_user_id):
        if self.user1._user_id == my_user_id:
            return self.user2
        return self.user1
