from tracker import User


all_users = {}
current_session_user = None


def register_user(username: str, email: str, password: str) -> str:
    if username in User.used_usernames:
        return "Error: Username already used."
    if email in User.used_emails:
        return "Error: Email already registered."
    
    new_user = User(username, email, password)
    all_users[username] = new_user
    return f"User '{username}' registered successfully."


def login_user(username: str, password: str) -> str:
    global current_session_user
    if username not in all_users:
        return "Error: User not found."
    
    selected_user = all_users[username]
    if selected_user._check_password(password):
        selected_user.is_logged_in = True
        current_session_user = selected_user
        return f"Welcome, {username}! Logged in successfully."
    return "Error: Wrong password."


def logout_user() -> str:
    """Logout the current user."""
    global current_session_user
    if current_session_user:
        current_session_user.is_logged_in = False
        current_session_user = None
        return "Logged out successfully."
    return "Error: No user currently logged in."


def add_habit(habit_name: str, frequency: str) -> str:
    """Add a habit for the currently logged in user. Frequency must be Daily, Weekly, or Monthly."""
    if not current_session_user or not current_session_user.is_logged_in:
        return "Error: Please login first."
    
    if frequency not in ("Daily", "Weekly", "Monthly"):
        return "Error: Frequency must be Daily, Weekly, or Monthly"
        
    habit = current_session_user.add_habit(habit_name, frequency)
    return f"Habit '{habit_name}' added with ID {habit._habit_id}."


def view_habits() -> str:
    """View habits for the currently logged in user."""
    if not current_session_user or not current_session_user.is_logged_in:
        return "Error: Please login first."
    
    if not current_session_user.habits:
        return "You have no habits added."
        
    result = []
    for habit in current_session_user.habits.values():
        status = "Done" if habit.completion_status else "Pending"
        created = habit.created_at.strftime("%Y-%m-%d %H:%M")
        result.append(f"ID: {habit._habit_id} | Habit: {habit.habit_name} | Freq: {habit.frequency} | Status: {status} | Created: {created}")
    return "\n".join(result)


def mark_habit_done(habit_id: int, notes: str = "") -> str:
    """Mark a habit as complete by its ID."""
    if not current_session_user or not current_session_user.is_logged_in:
        return "Error: Please login first."
    
    if habit_id not in current_session_user.habits:
        return f"Error: Habit ID {habit_id} not found."
        
    current_session_user.mark_habit_complete(habit_id, notes)
    return f"Habit ID {habit_id} marked as complete."


def delete_habit(habit_id: int) -> str:
    """Delete a habit by its ID."""
    if not current_session_user or not current_session_user.is_logged_in:
        return "Error: Please login first."
    
    if habit_id not in current_session_user.habits:
        return f"Error: Habit ID {habit_id} not found."
        
    removed_habit = current_session_user.habits.pop(habit_id)
    return f"Habit '{removed_habit.habit_name}' deleted."


def get_user_list() -> str:
    """Get a list of all registered users (useful for adding friends)."""
    if not current_session_user or not current_session_user.is_logged_in:
        return "Error: Please login first."
    
    users = [u for u in all_users if u != current_session_user.username]
    if not users:
        return "No other users available."
    return "Users: " + ", ".join(users)


def add_friend(friend_username: str) -> str:
    """Send a friend request to a user by username."""
    if not current_session_user or not current_session_user.is_logged_in:
        return "Error: Please login first."
        
    if friend_username not in all_users:
        return "Error: User not found."
        
    friend = all_users[friend_username]
    current_session_user.send_friend_request(friend)
    return f"Sent friend request to {friend_username}."


def view_friends() -> str:
    """View the friends of the currently logged in user."""
    if not current_session_user or not current_session_user.is_logged_in:
        return "Error: Please login first."
        
    if not current_session_user.friendships:
        return "You have no friends."
        
    result = []
    for friendship in current_session_user.friendships:
        friend = friendship.get_friend(current_session_user._user_id)
        since = friendship.since.strftime("%Y-%m-%d")
        result.append(f"{friend.username} (Friends since {since})")
    return "\n".join(result)


def delete_user() -> str:
    """Delete the current user account."""
    if not current_session_user or not current_session_user.is_logged_in:
        return "Error: Please login first."
        
    username = current_session_user.username
    current_session_user.remove_details(current_session_user.username, current_session_user.email)
    del all_users[username]
    
    global current_session_user
    current_session_user = None
    
    return f"User {username} deleted successfully."