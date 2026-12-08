# import bcrypt
import bcrypt
from pathlib import Path

#file settings
USERS_FILE = Path("DATA/users.csv")

#Password Hashing
def generate_hash(password):
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")

#Checking the password against the hash
def is_valid_hash(password, hashed):
    return bcrypt.checkpw(
        password.encode('utf-8'), 
        hashed.encode('utf-8')
        ) 

#Checking if the user exists in the stored file
def user_exists(username):
    if not USERS_FILE.exists():
        return False

    with open(USERS_FILE, "r") as file:
        for line in file:
            stored_username, hashed = line.strip().split(",", 1)

            if stored_username.lower() == username.lower():
                return True

    return False

#Register a new user
def register_user(username, password):

    if not username or "," in username:
        print("Invalid username")
        return False

    if len(password) < 8:
        print("Password must be at least 8 characters")
        return False

    if user_exists(username):
        print("Username already exists")
        return False

    hashed = generate_hash(password)

    USERS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(USERS_FILE, "a") as file:
        file.write(username + "," + hashed + "\n")

    print("Registration successful")
    return True

#Login user
def login_user(username, password):
    if not USERS_FILE.exists():
        print("Invalid username or password")
        return False
    with open(USERS_FILE, "r") as file:
        for line in file:
            stored_username, hashed = line.strip().split(",", 1)

            if stored_username.lower() == username.lower():
                if is_valid_hash(password, hashed):
                    print("Login successful")
                    return True

    print("Invalid username or password")
    return False


def main():
    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            register_user(username, password)

        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")
            login_user(username, password)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
