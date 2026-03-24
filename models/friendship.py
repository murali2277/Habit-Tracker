from datetime import datetime

class Friendship:
    _next_friendship_id = 1

    def __init__(self, user1, user2, friendship_id=None, since=None):
        self._friendship_id = friendship_id or Friendship._next_friendship_id
        if not friendship_id:
            Friendship._next_friendship_id += 1

        self.user1 = user1
        self.user2 = user2
        self.since = since if since else datetime.now()

    def involves(self, user_id_1, user_id_2):
        return {self.user1._user_id, self.user2._user_id}

    def get_friend(self, my_user_id):
        if self.user1._user_id == my_user_id:
            return self.user2
        return self.user1
