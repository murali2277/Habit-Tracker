# Habit Tracker (Console Project)

A Python console-based habit tracker with authentication, habit management, and friendship features.

## Project Workflow

This application runs in a loop and switches between a guest menu and a logged-in user menu.

### 1) Application Start

- Entry point: `main.py`
- `main()` creates:
  - `AuthService` for user/session management
  - `AuthController` for guest actions (register/login)
  - `UserController` for logged-in actions (habits/friends/account)
- The app continuously checks `auth_service.current_user`:
  - If `None`: show guest menu
  - Otherwise: show user menu

### 2) Guest Flow (Not Logged In)

Handled by `AuthController` + `AuthView`:

- Register
  - Collect username, email, password
  - Call `AuthService.register(...)`
  - Service validates uniqueness and creates a `User`
- Login
  - Collect username and password
  - Call `AuthService.login(...)`
  - On success, user becomes `current_user`
- Exit

### 3) Logged-In Flow

Handled by `UserController`, `FriendshipController`, and `UserView`:

- Add Habit
  - Input habit name + frequency
  - Validate frequency against `Habit.allowed_frequencies`
  - Create `Habit` and store in current user's `habits` dict
- View Habits
  - `UserView.display_habits(...)` prints tabular habit details
- Mark Habit Complete
  - Select habit id and set completion flag
- Delete Habit
  - Remove selected habit from current user's habit collection
- Add Friend
  - Choose another username
  - Validate not already friends
  - Create a `Friendship` object and attach to both users
- View Friends
  - Display friend list with friendship start date
- Delete User
  - Remove current user from `AuthService.all_users`
- Logout
  - Clear current session user and return to guest flow

## Architecture Overview

- `controllers/`: Handles user inputs and action routing
- `services/`: Business logic and session/user store (`AuthService`)
- `models/`: Core entities (`User`, `Habit`, `Friendship`)
- `views/`: Console output formatting (menus, listings)
- `utils/`: Input helpers and validations
- `src/habit_tracker/`: Older alternate implementation (`server.py` + `tracker.py`)

## OOP Concepts Used In This Project

### 1) Classes and Objects

- Classes define domain entities: `User`, `Habit`, `Friendship`, plus controller/service/view classes.
- Runtime objects are created for users, habits, friendships, and app components.

### 2) Encapsulation

- `User` stores password as a private attribute `__password`.
- Password is accessed/validated through methods (`_encrypt_password`, `check_password`) rather than direct public access.
- Internal ids use underscore naming like `_user_id`, `_habit_id`, `_friendship_id` to signal protected/internal use.

### 3) Abstraction

- Controllers call service/model methods without exposing low-level internals.
- Example: `AuthController` uses `AuthService.register/login` and does not manage password encryption directly.

### 4) Composition / Association

- A `User` owns many `Habit` objects (`user.habits`).
- A `User` is associated with other users through `Friendship` objects (`user.friendships`).
- Controllers depend on service objects via constructor injection.

### 5) Class Attributes and Class Methods

- Shared class state is used for id counters and constraints:
  - `User._next_user_id`
  - `Habit.next_habit_id` (or `_next_habit_id` in alternate module)
  - `Friendship._next_friendship_id`
- `@classmethod` factory methods are used for deserialization (`from_dict`) in model classes.

## Notes

- Current data is in-memory in the active flow (`AuthService.all_users`), so restarting the app resets runtime data.
- Some persistence-related methods are present but currently commented out.
- There are two model implementations (`models/` and `src/habit_tracker/tracker.py`); the active app flow uses the layered structure from project root (`main.py`).

## How To Run

From the project root:

```bash
python main.py
```
