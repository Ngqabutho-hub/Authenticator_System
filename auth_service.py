from file_util import load_json

def existing_username(username):
    data = load_json()
    
    for user in data:
        if user["username"] == username:
            return True
        
    return False


def verify_password(username, password):
    data = load_json()
    
    for user in data:
        if user["username"] == username and user["password"] == password:
            return True
        
    return False