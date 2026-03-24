def validate_email(email):
    return "@" in email and "." in email

def validate_username(username):
    return len(username) >= 3

def read_number(prompt=">> "):
    user_input = input(prompt).strip()
    if user_input.isdigit():
        return int(user_input)
    return -1
