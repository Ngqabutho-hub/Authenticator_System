import json
from pathlib import Path
FILE_NAME = "users.json"

def create_json():
    file = FILE_NAME
    path = Path(file)

    if path.exists():
        return
    
    with open(file, "w") as f:
        json.dump([], f)
        

def load_json():
    file = FILE_NAME

    with open(file, "r") as f:
        file_data = json.load(f)
        return file_data
    
def save_user(user):
    users = load_json()
    users.append(user)

    with open(FILE_NAME, "w") as f:
        json.dump(users, f)

create_json()
load_json()