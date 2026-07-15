import auth_service
import file_util

def main():
    prompts = "Available prompts:\n\t 1) Sign in.\n\t 2) Sign up.\n"
    print("Welcome. ")
    print(prompts)

    option_prompt = input("Enter your prompt: ")

    prompt = option_prompt.lower()

    if prompt == "1" or prompt == "sign in":
        sign_in()

    elif prompt == "2" or prompt == "sign up":
        sign_up()

    else:
        print(f"Invalid input: {prompts}")
    

def sign_in():
    username = input("Username: ")
    password = input("Password: ")
    if auth_service.existing_username(username) and auth_service.verify_password(username,password):
        print(f"Welcom back {username}")
    else:
        print("Unsuccessful sign in, please check your username and password")

def sign_up():
    name = input("Name: ")
    username = input("Username: ")
    if auth_service.existing_username(username):
        print("Username already in use")
    else:
        password = input("Password: ")
        new_user = {"name": name, "username": username, "password": password}
        file_util.save_user(new_user)
        print("Registration successful ")
main()
