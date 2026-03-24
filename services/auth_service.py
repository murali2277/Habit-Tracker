from models.user import User

class AuthService:
    def __init__(self):
        self.all_users = {}
        self.current_user = None

    def register(self, username, email, password):
        if username in self.all_users:
            return False, "Username already used"
            
        for u in self.all_users.values():
            if u.email == email:
                return False, "Email already registered"

        new_user = User(username, email, password)
        self.all_users[username] = new_user
        return True, f"User '{username}' registered successfully."

    def login(self, username, password):
        if username not in self.all_users:
            return False, "User not found. register first."

        user = self.all_users[username]
        if user.check_password(password):
            self.current_user = user
            user.is_logged_in = True
            return True, f"Welcome, {user.username}!"
        
        return False, "Wrong password"

    def logout(self):
        if self.current_user:
            self.current_user.is_logged_in = False
            self.current_user = None
            print("Logged out successfully")

    def delete_current_user(self):
        if self.current_user:
            username = self.current_user.username
            del self.all_users[username]
            self.current_user = None
            return True
        return False
