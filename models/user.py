from datetime import datetime

class Habit:
    next_habit_id = 1
    def __init__(self, user_id, habit_name, frequency, habit_id=None, completion_status=False, created_at=None):
        self._user_id = user_id
        self.habit_name = habit_name
        self.frequency = frequency
        self.completion_status = completion_status
        self.created_at = created_at if created_at else datetime.now()
        
        self._habit_id = Habit.next_habit_id
        Habit.next_habit_id += 1

    allowed_frequencies = ("Daily", "Weekly", "Monthly")

    def mark_complete(self):
        self.completion_status = True
        
    def to_dict(self):
        return {
            "habit_id": self._habit_id,
            "habit_name": self.habit_name,
            "frequency": self.frequency,
            "completion_status": self.completion_status,
            "created_at": self.created_at.isoformat()
        }
        
    @classmethod
    def from_dict(cls, data, user_id):
        return cls(
            user_id=user_id,
            habit_name=data["habit_name"],
            frequency=data["frequency"],
            habit_id=data["habit_id"],
            completion_status=data["completion_status"],
            created_at=datetime.fromisoformat(data["created_at"])
        )

class User:
    _next_user_id = 1
    def __init__(self, username, email, password, is_encrypted=False, user_id=None):
        self._user_id = user_id or User._next_user_id
        if not user_id:
            User._next_user_id += 1

        self.username = username
        self.email = email
        self.__password = password if is_encrypted else self._encrypt_password(password)
        
        self.is_logged_in = False
        self.habits = {}
        self.friendships = []

    def _encrypt_password(self, password):
        encrypted = ""
        for ch in password:
            encrypted += chr(ord(ch) + 3)
        return encrypted

    def check_password(self, password):
        return self.__password == self._encrypt_password(password)

    def to_dict(self):
        return {
            "user_id": self._user_id,
            "username": self.username,
            "email": self.email,
            "password": self.__password,
            "habits": [h.to_dict() for h in self.habits.values()]
        }

    @classmethod
    def from_dict(cls, data):
        u = cls(
            username=data.get("username", "Unknown"),
            email=data.get("email", "Unknown"),
            password=data.get("password", ""),
            is_encrypted=True,
            user_id=data.get("user_id", None)
        )
        for h_data in data.get("habits", []):
            try:
                h = Habit.from_dict(h_data, u._user_id)
                u.habits[h._habit_id] = h
            except Exception:
                pass
        return u
