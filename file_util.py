import json
from pathlib import Path

def create_json():
    file = "users.json"
    path = Path(file)

    if path.exists():
        return
    
    with open(file, "w") as f:
        json.dump([], f)
        

def load_json():
    file = "users.json"

    with open(file, "r") as f:
        file_data = json.load(f)
        return file_data
    

create_json()
load_json()