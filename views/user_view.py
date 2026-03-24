class UserView:
    @staticmethod
    def display_user_menu(username):
        print(f"\n{username}'s Menu")
        print("1. Add Habit")
        print("2. View Habits")
        print("3. Mark Habit Complete")
        print("4. Delete Habit")
        print("5. Add Friend")
        print("6. View Friends")
        print("7. Delete Friend")
        print("8. Create Post")
        print("9. Logout")
        print("0. Exit")

    @staticmethod
    def display_habits(user):
        if len(user.habits) == 0:
            print("You have no habits added")
            return

        print("\nYour Habits")
        header = f"{'ID':<5} {'Habit':<20} {'Freq':<10} {'Status':<10} {'Created'}"
        print(header)

        for habit in user.habits.values():
            status = "Done" if habit.completion_status else "Pending"
            created = habit.created_at.strftime("%Y-%m-%d %H:%M")
            row = (f"{habit._habit_id:<5} {habit.habit_name:<20} {habit.frequency:<10} "
                   f"{status:<10} {created}")
            print(row)
        print()

    @staticmethod
    def display_friends(user):
        if len(user.friendships) == 0:
            print("You have no friends")
            return

        print(f"\n{user.username}'s Friends")
        for friendship in user.friendships:
            friend = friendship.get_friend(user._user_id)
            since = friendship.since.strftime("%Y-%m-%d")
            print(f"{friend.username} {since}")
        print()
