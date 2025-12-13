import bcrypt
import os
import re
USER_DATA_FILE = "users.txt"

def hash_password(plain_text_password):
    """Hashes a password using bcrypt with automatic salt generation"""
    # Encoding the password to bytes, as required by bcrypt
    password_bytes = plain_text_password.encode("utf-8")
    # Generating a salt 
    salt = bcrypt.gensalt()
    # Hashing the password
    hashed_password = bcrypt.hashpw(password_bytes, salt)
    # Decoding the hash back to string to store in a text file
    return hashed_password.decode("utf-8")

def verify_password(plain_text_password, hashed_password):
    """Verifies the plain password against the stored bcrypt hash"""
    plain_text_password_bytes = plain_text_password.encode("utf-8")
    hashed_password_bytes = hashed_password.encode("utf-8")
    return bcrypt.checkpw(plain_text_password_bytes, hashed_password_bytes)

def register_user(username, password):
    """Registers a new user by hashing their password and storing their credentials"""

    if user_exists(username) == False: # If the user does not exist

        # The hash_password function is called, therefore hashing the password
        hashed_password = hash_password(password)

        # Appends the new user to the "users.txt" file
        with open(USER_DATA_FILE, "a") as file:
            file.write(f"{username},{hashed_password}\n")

        return True
    
    else: # If the user exists
        return False

def user_exists(username):
    # If the "users.txt" file does not exist
    if not os.path.exists(USER_DATA_FILE):
        with open(USER_DATA_FILE, "w") as file:
            pass
    
    # Checking whether the username already exists in the "users.txt" file
    with open(USER_DATA_FILE, "r") as file:
        for line in file:
            if line.strip().split(",")[0] == username:
                return True
            
    return False # If the username does not exist

def login_user(username, password):
    """Authenticates a user by verifying their username and password"""

    if user_exists(username):
            with open(USER_DATA_FILE, "r") as file:
                for line in file:
                    username, hashed_password = line.strip().split(",")
                    if verify_password(password, hashed_password):
                        return True, None
                    
                    else:
                        return False, "Error: Invalid Password"
    
    else:
        return False, "Error: Username not found"

def validate_username(username):    
    """Validates the username format"""
    pattern = r"^[A-Za-z0-9]+$"

    if re.fullmatch(pattern, username) and (3 <= len(username) <= 20):
        return True, "Valid Username"
    
    else:
        return False, "Invalid Username. Your username can only contain lowercase letters, uppercase letters, digits and must be between 3 - 20 characters"

def validate_password(password):
    """Validates the Password Strength"""
    pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d).+$"

    if re.fullmatch(pattern, password) and (6 <= len(password) <= 50):
        return True, "Valid Password"
    
    else:
        return False, "Invalid Password! Your password must contain a lowercase letter, an uppercase letter, a digit and must be between 6 and 50 characters"

def display_menu():
    """Displays the main menu options."""
    print("\n" + "="*50)
    print(" MULTI-DOMAIN INTELLIGENCE PLATFORM")
    print(" Secure Authentication System")
    print("="*50)
    print("\n[1] Register a new user")
    print("[2] Login")
    print("[3] Exit")
    print("-"*50)


def main():
    """Main program loop."""
    print("\nWelcome to the Week 7 Authentication System!")

    while True:
        display_menu()
        choice = input("\nPlease select an option (1-3): ").strip()

        if choice == "1":
            # Registration flow
            print("\n--- USER REGISTRATION ---")
            username = input("Enter a username: ").strip()

            # Validate username
            is_valid, error_msg = validate_username(username)
            if not is_valid:
                print(f"Error: {error_msg}")
                continue

            password = input("Enter a password: ").strip()
             # Validate password
            is_valid, error_msg = validate_password(password)
            if not is_valid:
                print(f"Error: {error_msg}")
                continue

            # Confirm password
            password_confirm = input("Confirm password: ").strip()
            if password != password_confirm:
                print("Error: Passwords do not match.")
                continue

            if register_user(username, password):
                print(f"Success: User \"{username}\" registered successfully! ")

            else:
                print(f"Error: Username \"{username}\" already exists")

        elif choice == "2":
            # Login flow
            print("\n--- USER LOGIN ---")
            username = input("Enter your username: ").strip()
            password = input("Enter your password: ").strip()

            # Attempt login
            login_successful, details = login_user(username, password)
            
            if login_successful:
                print(f"Success: Welcome, {username}!")

            else:
                print(f"{details}")

        elif choice == "3":
            # Exit
            print("\nThank you for using the authentication system.")
            print("Exiting...")
            break

        else:
            print("\nError: Invalid option. Please select 1, 2, or 3.")
        
        
if __name__ == "__main__":
    main()




