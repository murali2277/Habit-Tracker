from datetime import datetime, date


class User:
    _id_counter = 0
    _registered_emails = set()
    _registered_usernames = set()

    def __init__(self, username, email, password):
        if email in User._registered_emails:
            raise ValueError(f"Email '{email}' is already registered.")
        if username in User._registered_usernames:
            raise ValueError(f"Username '{username}' is already taken.")

        User._id_counter += 1
        self.user_id = User._id_counter
        self.username = username
        self.email = email
        self.__password = self._hash_password(password)

        User._registered_emails.add(email)
        User._registered_usernames.add(username)

        self._is_logged_in = False
        self.habits = {}
        self.friendships = []

        print(f"User '{self.username}' registered successfully (ID: {self.user_id}).")

    @staticmethod
    def _hash_password(password):
        return "".join(chr(ord(ch) + 3) for ch in password)

    def _verify_password(self, password):
        return self.__password == self._hash_password(password)

    def login(self, password):
        if self._is_logged_in:
            print(f"'{self.username}' is already logged in.")
            return True

        if self._verify_password(password):
            self._is_logged_in = True
            print(f"Welcome back, {self.username}!")
            return True
        else:
            print("Incorrect password.")
            return False

    def logout(self):
        if not self._is_logged_in:
            print("You are not logged in.")
            return
        self._is_logged_in = False
        print(f"'{self.username}' logged out successfully.")

    def _require_login(self):
        if not self._is_logged_in:
            raise PermissionError("Login required to perform this action.")

    def add_habit(self, habit_name, frequency):
        self._require_login()
        habit = Habit(self.user_id, habit_name, frequency)
        self.habits[habit.habit_id] = habit
        print(f"Habit '{habit_name}' added (ID: {habit.habit_id}, Frequency: {frequency}).")
        return habit

    def delete_habit(self, habit_id):
        self._require_login()
        if habit_id not in self.habits:
            print(f"No habit with ID {habit_id} found.")
            return
        removed = self.habits.pop(habit_id)
        print(f"Habit '{removed.habit_name}' deleted.")

    def display_habits(self):
        self._require_login()
        if not self.habits:
            print("You have no habits yet.")
            return

        print(f"\n{'ID':<5} {'Habit':<20} {'Frequency':<12} {'Status':<12} {'Created'}")
        print("-" * 70)
        for habit in self.habits.values():
            status = "Done" if habit.completion_status else "Pending"
            created = habit.created_at.strftime("%Y-%m-%d %H:%M")
            print(f"{habit.habit_id:<5} {habit.habit_name:<20} {habit.frequency:<12} {status:<12} {created}")
        print()

    def mark_habit_complete(self, habit_id, notes=""):
        self._require_login()
        if habit_id not in self.habits:
            print(f"No habit with ID {habit_id} found.")
            return
        habit = self.habits[habit_id]
        habit.mark_complete()
        log = habit.add_log(completed=True, notes=notes)
        print(f"Habit '{habit.habit_name}' marked complete for {log.log_date}.")
        return log

    def view_habit_logs(self, habit_id):
        self._require_login()
        if habit_id not in self.habits:
            print(f"No habit with ID {habit_id} found.")
            return
        self.habits[habit_id].display_logs()

    def send_friend_request(self, other_user):
        self._require_login()
        if not isinstance(other_user, User):
            print("Invalid user.")
            return

        if other_user.user_id == self.user_id:
            print("You cannot add yourself as a friend.")
            return

        for f in self.friendships:
            if f.involves(self.user_id, other_user.user_id):
                print(f"You are already friends with '{other_user.username}'.")
                return

        friendship = Friendship(self, other_user)
        self.friendships.append(friendship)
        other_user.friendships.append(friendship)
        print(f"You are now friends with '{other_user.username}'!")
        return friendship

    def display_friends(self):
        self._require_login()
        if not self.friendships:
            print("You have no friends yet.")
            return

        print(f"\n--- {self.username}'s Friends ---")
        for f in self.friendships:
            friend = f.get_friend(self.user_id)
            print(f"  - {friend.username}  (friends since {f.since.strftime('%Y-%m-%d')})")
        print()

    def __str__(self):
        return f"User(id={self.user_id}, username='{self.username}', email='{self.email}')"

    def __repr__(self):
        return self.__str__()


class Habit:
    _id_counter = 0
    VALID_FREQUENCIES = ("Daily", "Weekly", "Monthly")

    def __init__(self, user_id, habit_name, frequency):
        if frequency not in Habit.VALID_FREQUENCIES:
            raise ValueError(f"Frequency must be one of {Habit.VALID_FREQUENCIES}.")

        Habit._id_counter += 1
        self.habit_id = Habit._id_counter
        self.user_id = user_id
        self.habit_name = habit_name
        self.frequency = frequency
        self.completion_status = False
        self.created_at = datetime.now()
        self.logs = []

    def mark_complete(self):
        self.completion_status = True

    def reset_status(self):
        self.completion_status = False

    def add_log(self, completed=True, notes=""):
        log = HabitLog(self.habit_id, completed=completed, notes=notes)
        self.logs.append(log)
        return log

    def display_logs(self):
        if not self.logs:
            print(f"No logs for habit '{self.habit_name}'.")
            return

        print(f"\n--- Logs for '{self.habit_name}' ---")
        print(f"{'ID':<5} {'Date':<14} {'Done':<8} {'Notes'}")
        print("-" * 55)
        for log in self.logs:
            done = "Yes" if log.completed else "No"
            print(f"{log.log_id:<5} {str(log.log_date):<14} {done:<8} {log.notes}")
        print()

    def get_completion_rate(self):
        if not self.logs:
            return 0.0
        completed = sum(1 for log in self.logs if log.completed)
        return round((completed / len(self.logs)) * 100, 2)

    def get_current_streak(self):
        if not self.logs:
            return 0
        sorted_logs = sorted(self.logs, key=lambda l: l.log_date, reverse=True)
        streak = 0
        for log in sorted_logs:
            if log.completed:
                streak += 1
            else:
                break
        return streak

    def __str__(self):
        status = "Done" if self.completion_status else "Pending"
        return f"Habit(id={self.habit_id}, name='{self.habit_name}', freq='{self.frequency}', status={status})"

    def __repr__(self):
        return self.__str__()


class HabitLog:
    _id_counter = 0

    def __init__(self, habit_id, completed=False, notes=""):
        HabitLog._id_counter += 1
        self.log_id = HabitLog._id_counter
        self.habit_id = habit_id
        self.log_date = date.today()
        self.completed = completed
        self.notes = notes

    def __str__(self):
        done = "Completed" if self.completed else "Missed"
        return f"HabitLog(id={self.log_id}, date={self.log_date}, status={done})"

    def __repr__(self):
        return self.__str__()


class Friendship:
    _id_counter = 0

    def __init__(self, user1, user2):
        Friendship._id_counter += 1
        self.friendship_id = Friendship._id_counter
        self.user1 = user1
        self.user2 = user2
        self.since = datetime.now()

    def involves(self, uid1, uid2):
        ids = {self.user1.user_id, self.user2.user_id}
        return {uid1, uid2} == ids

    def get_friend(self, my_user_id):
        if self.user1.user_id == my_user_id:
            return self.user2
        return self.user1

    def __str__(self):
        return (f"Friendship(id={self.friendship_id}, "
                f"{self.user1.username} <-> {self.user2.username}, "
                f"since={self.since.strftime('%Y-%m-%d')})")

    def __repr__(self):
        return self.__str__()
