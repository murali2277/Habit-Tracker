from models.friendship import Friendship
from views.user_view import UserView

class FriendshipController:
    def __init__(self, auth_service):
        self.auth_service = auth_service

    def add_friend(self):
        print("\nUsers you can add")
        users = self.auth_service.all_users
        current_username = self.auth_service.current_user.username
        
        for username in users:
            if username != current_username:
                print(f"{username}")
                
        friend_name = input("Enter username to add: ").strip()
        if friend_name not in users:
            print("User not found.")
            return

        friend = users[friend_name]
        
        for friendship in self.auth_service.current_user.friendships:
            if friendship.involves(self.auth_service.current_user._user_id, friend._user_id):
                print(f"You are already friends with '{friend.username}'.")
                return

        new_friendship = Friendship(self.auth_service.current_user, friend)
        self.auth_service.current_user.friendships.append(new_friendship)
        friend.friendships.append(new_friendship)
        
        print(f"You are now friends with '{friend.username}'.")

    def view_friends(self):
        UserView.display_friends(self.auth_service.current_user)
